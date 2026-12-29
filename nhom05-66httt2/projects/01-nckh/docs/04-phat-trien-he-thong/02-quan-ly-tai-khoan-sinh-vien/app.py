"""Smart Study — WBS 4.1.3 / #16. Local MVP account service."""
import argparse
import getpass
import hmac
import os
import re
import secrets
import sqlite3
import time
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path

import jwt
from fastapi import Depends, FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from pydantic import BaseModel, ConfigDict, Field, field_validator

try:
    import bcrypt
except ImportError:
    # Local isolated test runner only: Linux crypt uses standard bcrypt format.
    if os.environ.get("SMART_STUDY_TEST_CRYPT") != "1":
        raise
    import crypt
    bcrypt = None

ROOT = Path(__file__).resolve().parent
PREFIX = "/api/v1"
EMAIL_RE = re.compile(r"[^\s@]+@[^\s@]+\.[^\s@]+")
CODE_RE = re.compile(r"[A-Za-z0-9-]{1,20}")

def password_bytes(value):
    if len(value) < 8 or len(value.encode("utf-8")) > 72 or "\x00" in value:
        raise ValueError("Mật khẩu cần ít nhất 8 ký tự, tối đa 72 byte UTF-8.")
    return value.encode("utf-8")

def hash_password(value):
    raw = password_bytes(value)
    if bcrypt is not None:
        return bcrypt.hashpw(raw, bcrypt.gensalt(rounds=12)).decode()
    return crypt.crypt(value, crypt.mksalt(crypt.METHOD_BLOWFISH, rounds=4096))

def verify_password(value, stored):
    try:
        raw = password_bytes(value)
        if bcrypt is not None:
            return bcrypt.checkpw(raw, stored.encode())
        return hmac.compare_digest(crypt.crypt(value, stored), stored)
    except (ValueError, TypeError):
        return False

class Input(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=False)

class Profile(Input):
    full_name: str = Field(min_length=1, max_length=120)
    student_code: str = Field(min_length=1, max_length=20)
    class_name: str = Field(min_length=1, max_length=30)

    @field_validator("full_name", "class_name")
    @classmethod
    def not_blank(cls, value):
        value = value.strip()
        if not value or any(ord(c) < 32 for c in value):
            raise ValueError("Không được bỏ trống hoặc chứa ký tự điều khiển.")
        return value

    @field_validator("student_code")
    @classmethod
    def code(cls, value):
        value = value.strip().upper()
        if not CODE_RE.fullmatch(value):
            raise ValueError("Mã sinh viên chỉ gồm chữ, số hoặc dấu gạch nối.")
        return value

class Registration(Profile):
    email: str = Field(min_length=3, max_length=150)
    password: str = Field(min_length=8, max_length=72)

    @field_validator("email")
    @classmethod
    def valid_email(cls, value):
        value = value.strip().lower()
        if not EMAIL_RE.fullmatch(value):
            raise ValueError("Email không hợp lệ.")
        return value

    @field_validator("password")
    @classmethod
    def valid_password(cls, value):
        password_bytes(value)
        return value

class Login(Input):
    login: str = Field(min_length=1, max_length=150)
    password: str = Field(min_length=1, max_length=72)

class PasswordChange(Input):
    old_password: str = Field(min_length=1, max_length=72)
    new_password: str = Field(min_length=8, max_length=72)

    @field_validator("new_password")
    @classmethod
    def valid_password(cls, value):
        password_bytes(value)
        return value

class StatusChange(Input):
    is_active: bool = Field(strict=True)

def create_app(db_path=None, secret=None):
    path = Path(db_path or os.environ.get("SMART_STUDY_DB", ROOT / "student_accounts.sqlite3"))
    path.parent.mkdir(parents=True, exist_ok=True)
    key = secret or os.environ.get("SMART_STUDY_JWT_SECRET") or secrets.token_urlsafe(48)
    if len(key.encode()) < 32:
        raise ValueError("SMART_STUDY_JWT_SECRET cần ít nhất 32 byte.")

    @contextmanager
    def db():
        conn = sqlite3.connect(path, timeout=10)
        conn.row_factory = sqlite3.Row
        try:
            with conn:
                yield conn
        finally:
            conn.close()

    with db() as conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY, full_name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE COLLATE NOCASE,
            student_code TEXT NOT NULL UNIQUE COLLATE NOCASE, class_name TEXT NOT NULL,
            password_hash TEXT NOT NULL, role TEXT NOT NULL DEFAULT 'student'
                CHECK (role IN ('student','admin')),
            is_active INTEGER NOT NULL DEFAULT 1 CHECK (is_active IN (0,1)),
            created_at TEXT NOT NULL, token_version INTEGER NOT NULL DEFAULT 0
        )""")

    server = FastAPI(title="Smart Study | WBS 4.1.3", version="1.0.0")
    security = HTTPBearer(auto_error=False)

    def ok(data=None, message="OK"):
        return {"success": True, "data": data, "message": message}

    def abort(status, message):
        raise HTTPException(status, message)

    @server.exception_handler(HTTPException)
    async def http_error(request: Request, exc: HTTPException):
        codes = {400:"BAD_REQUEST", 401:"UNAUTHORIZED", 403:"FORBIDDEN",
                 404:"NOT_FOUND", 409:"CONFLICT", 422:"VALIDATION_ERROR"}
        return JSONResponse(status_code=exc.status_code, content={
            "success": False, "error":{"code":codes.get(exc.status_code,"ERROR"),
                                       "message":str(exc.detail)}})

    @server.exception_handler(RequestValidationError)
    async def validation_error(request: Request, exc: RequestValidationError):
        # Never return submitted values (especially passwords).
        fields = ", ".join(dict.fromkeys(str(e["loc"][-1]) for e in exc.errors()))
        return JSONResponse(status_code=422, content={"success":False,
            "error":{"code":"VALIDATION_ERROR","message":"Dữ liệu không hợp lệ: " + fields}})

    def public(row):
        return {k: (bool(row[k]) if k == "is_active" else row[k]) for k in
                ("id","full_name","email","student_code","class_name","role","is_active","created_at")}

    def token(row):
        now = int(time.time())
        return jwt.encode({"sub":str(row["id"]), "ver":row["token_version"],
                           "iat":now, "exp":now+3600, "iss":"smart-study-account"},
                          key, algorithm="HS256")

    def current(creds: HTTPAuthorizationCredentials = Depends(security)):
        if not creds or creds.scheme.lower() != "bearer":
            abort(401, "Cần đăng nhập.")
        try:
            payload = jwt.decode(creds.credentials, key, algorithms=["HS256"],
                                 issuer="smart-study-account",
                                 options={"require":["sub","ver","iat","exp","iss"]})
            uid = int(payload["sub"])
        except (jwt.InvalidTokenError, ValueError, TypeError, KeyError):
            abort(401, "Phiên đăng nhập không hợp lệ hoặc đã hết hạn.")
        with db() as conn:
            row = conn.execute("SELECT * FROM users WHERE id=?", (uid,)).fetchone()
        if not row:
            abort(401, "Phiên đăng nhập không hợp lệ.")
        if not row["is_active"]:
            abort(403, "Tài khoản đã bị khóa.")
        if row["token_version"] != payload["ver"]:
            abort(401, "Phiên đã bị thu hồi. Vui lòng đăng nhập lại.")
        return row

    def student(row=Depends(current)):
        if row["role"] != "student":
            abort(403, "Chức năng dành cho sinh viên.")
        return row

    def admin(row=Depends(current)):
        if row["role"] != "admin":
            abort(403, "Cần quyền quản trị viên.")
        return row

    def add_user(data, role="student"):
        try:
            with db() as conn:
                cur = conn.execute("""INSERT INTO users
                    (full_name,email,student_code,class_name,password_hash,role,created_at)
                    VALUES (?,?,?,?,?,?,?)""", (data.full_name,data.email,data.student_code,
                    data.class_name,hash_password(data.password),role,
                    datetime.now(timezone.utc).isoformat()))
                row = conn.execute("SELECT * FROM users WHERE id=?", (cur.lastrowid,)).fetchone()
                return public(row)
        except sqlite3.IntegrityError:
            abort(409, "Email hoặc mã sinh viên đã tồn tại.")

    server.state.add_user = add_user

    @server.get("/", response_class=HTMLResponse)
    def index():
        return HTMLResponse((ROOT / "index.html").read_text(encoding="utf-8"),
                            headers={"Cache-Control":"no-store"})

    @server.post(PREFIX + "/auth/register", status_code=201)
    def register(data: Registration):
        return ok(add_user(data), "Đăng ký thành công.")

    @server.post(PREFIX + "/auth/login")
    def login(data: Login):
        login_id = data.login.strip()
        # Email and student-code namespaces are distinct (code cannot contain @).
        field = "email" if "@" in login_id else "student_code"
        with db() as conn:
            row = conn.execute(f"SELECT * FROM users WHERE {field}=? COLLATE NOCASE", (login_id,)).fetchone()
        if row is None or not verify_password(data.password, row["password_hash"]):
            abort(401, "Thông tin đăng nhập không đúng.")
        if not row["is_active"]:
            abort(403, "Tài khoản đã bị khóa.")
        return ok({"access_token":token(row),"token_type":"bearer","expires_in":3600,
                   "user":public(row)}, "Đăng nhập thành công.")

    @server.post(PREFIX + "/auth/logout")
    def logout(row=Depends(current)):
        with db() as conn:
            conn.execute("UPDATE users SET token_version=token_version+1 WHERE id=?", (row["id"],))
        return ok(message="Đã đăng xuất; các phiên trước bị thu hồi.")

    @server.get(PREFIX + "/users/me")
    def me(row=Depends(student)):
        return ok(public(row))

    @server.put(PREFIX + "/users/me")
    def update_profile(data: Profile, row=Depends(student)):
        try:
            with db() as conn:
                conn.execute("UPDATE users SET full_name=?,student_code=?,class_name=? WHERE id=?",
                             (data.full_name,data.student_code,data.class_name,row["id"]))
                fresh = conn.execute("SELECT * FROM users WHERE id=?", (row["id"],)).fetchone()
                return ok(public(fresh), "Đã lưu tài khoản.")
        except sqlite3.IntegrityError:
            abort(409, "Mã sinh viên đã được sử dụng.")

    @server.put(PREFIX + "/users/me/password")
    def change_password(data: PasswordChange, row=Depends(student)):
        if not verify_password(data.old_password, row["password_hash"]):
            abort(400, "Mật khẩu hiện tại không đúng.")
        if data.old_password == data.new_password:
            abort(400, "Mật khẩu mới phải khác mật khẩu hiện tại.")
        new_hash = hash_password(data.new_password)
        with db() as conn:
            changed = conn.execute("""UPDATE users SET password_hash=?,token_version=token_version+1
                WHERE id=? AND password_hash=? AND is_active=1""",
                (new_hash,row["id"],row["password_hash"])).rowcount
            if not changed:
                abort(409, "Tài khoản đã thay đổi. Vui lòng đăng nhập lại.")
        return ok(message="Đổi mật khẩu thành công. Vui lòng đăng nhập lại.")

    @server.patch(PREFIX + "/admin/users/{user_id}")
    def status(user_id: int, data: StatusChange, row=Depends(admin)):
        # Narrow integration hook for #26: this module only changes student active status.
        with db() as conn:
            cur = conn.execute("""UPDATE users SET is_active=?,token_version=token_version+1
                WHERE id=? AND role='student'""", (int(data.is_active),user_id))
            if not cur.rowcount:
                abort(404, "Không tìm thấy tài khoản sinh viên.")
            return ok(public(conn.execute("SELECT * FROM users WHERE id=?", (user_id,)).fetchone()),
                      "Đã cập nhật trạng thái tài khoản.")

    return server

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Smart Study local account module")
    parser.add_argument("--db", default=str(ROOT / "student_accounts.sqlite3"))
    parser.add_argument("--port", type=int, default=8000)
    parser.add_argument("--create-admin", action="store_true", help="Create admin locally; never via public registration")
    args = parser.parse_args()
    app = create_app(args.db)
    if args.create_admin:
        try:
            data = Registration(full_name=input("Họ tên Admin: "), email=input("Email: "),
                                student_code=input("Mã Admin: "), class_name="Admin",
                                password=getpass.getpass("Mật khẩu: "))
            print("Đã tạo:", app.state.add_user(data, "admin")["email"])
        except (ValueError, HTTPException) as exc:
            # Avoid printing validation input that may include the password.
            print("Không tạo được Admin. Kiểm tra dữ liệu hoặc email/mã trùng.")
            raise SystemExit(1)
    else:
        import uvicorn
        uvicorn.run(app, host="127.0.0.1", port=args.port)
