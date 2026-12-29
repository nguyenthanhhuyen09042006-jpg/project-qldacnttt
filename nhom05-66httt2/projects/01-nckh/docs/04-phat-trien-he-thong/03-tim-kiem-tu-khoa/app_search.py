"""Smart Study #20 / WBS 4.3.1. Integrates the #16 account app without modifying it."""
import argparse
import getpass
import importlib.util
import os
import re
import secrets
import sqlite3
import unicodedata
from contextlib import contextmanager
from pathlib import Path
from datetime import datetime, timezone

import jwt
from fastapi import Depends, HTTPException, Query
from fastapi.responses import HTMLResponse
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

ROOT = Path(__file__).resolve().parent
ACCOUNT_PATH = ROOT.parent / "02-quan-ly-tai-khoan-sinh-vien" / "app.py"
spec = importlib.util.spec_from_file_location("smart_study_accounts", ACCOUNT_PATH)
accounts = importlib.util.module_from_spec(spec)
spec.loader.exec_module(accounts)
DEFAULT_DB = ROOT / "keyword_demo.sqlite3"
PREFIX = "/api/v1"
WEIGHTS = (5, 3, 2, 1, 1)

def words(value):
    """Unicode decomposition, Vietnamese đ/Đ, case folding, literal word tokens."""
    value = unicodedata.normalize("NFKD", (value or "").casefold()).replace("đ", "d")
    value = "".join(ch for ch in value if not unicodedata.combining(ch))
    return re.findall(r"[^\W_]+", value, flags=re.UNICODE)

def query_terms(q):
    terms = list(dict.fromkeys(words(q)))
    if not terms or len(terms) > 20:
        raise HTTPException(422, "Nhập từ khóa có 1–20 từ có nghĩa.")
    return terms

@contextmanager
def connect(path):
    conn = sqlite3.connect(path, timeout=10)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys=ON")
    try:
        with conn:
            yield conn
    finally:
        conn.close()

def setup_schema(path):
    # Compatible field names with WBS 3.2; no destructive migration.
    with connect(path) as db:
        db.executescript("""
        CREATE TABLE IF NOT EXISTS courses(
            id INTEGER PRIMARY KEY, course_code TEXT UNIQUE NOT NULL, course_name TEXT NOT NULL,
            department TEXT);
        CREATE TABLE IF NOT EXISTS topics(
            id INTEGER PRIMARY KEY, topic_name TEXT UNIQUE NOT NULL, description TEXT);
        CREATE TABLE IF NOT EXISTS documents(
            id INTEGER PRIMARY KEY, title TEXT NOT NULL, description TEXT,
            file_path TEXT NOT NULL, file_type TEXT NOT NULL
                CHECK(file_type IN ('pdf','docx','pptx')),
            file_size_bytes INTEGER NOT NULL CHECK(file_size_bytes BETWEEN 0 AND 20971520),
            course_id INTEGER NOT NULL REFERENCES courses(id),
            uploader_id INTEGER NOT NULL REFERENCES users(id),
            approval_status TEXT NOT NULL DEFAULT 'pending'
                CHECK(approval_status IN ('pending','approved','rejected','flagged')),
            rejection_reason TEXT, download_count INTEGER NOT NULL DEFAULT 0,
            created_at TEXT NOT NULL, approved_at TEXT);
        CREATE TABLE IF NOT EXISTS document_topics(
            document_id INTEGER REFERENCES documents(id) ON DELETE CASCADE,
            topic_id INTEGER REFERENCES topics(id), PRIMARY KEY(document_id,topic_id));
        CREATE TABLE IF NOT EXISTS document_chunks(
            id INTEGER PRIMARY KEY, document_id INTEGER NOT NULL REFERENCES documents(id) ON DELETE CASCADE,
            chunk_index INTEGER NOT NULL, chunk_text TEXT NOT NULL,
            token_count INTEGER NOT NULL DEFAULT 0, faiss_vector_id INTEGER UNIQUE,
            UNIQUE(document_id,chunk_index));
        CREATE INDEX IF NOT EXISTS idx_keyword_docs_status_course ON documents(approval_status,course_id);
        CREATE INDEX IF NOT EXISTS idx_keyword_topics_doc ON document_topics(topic_id,document_id);
        """)

class SQLiteSearch:
    def __init__(self,path):
        self.path = path
        setup_schema(path)

    def facets(self):
        with connect(self.path) as db:
            courses = db.execute("""SELECT DISTINCT c.id,c.course_name AS name FROM courses c
                JOIN documents d ON d.course_id=c.id WHERE d.approval_status='approved'
                ORDER BY name,c.id""").fetchall()
            topics = db.execute("""SELECT DISTINCT t.id,t.topic_name AS name FROM topics t
                JOIN document_topics dt ON dt.topic_id=t.id JOIN documents d ON d.id=dt.document_id
                WHERE d.approval_status='approved' ORDER BY name,t.id""").fetchall()
            return {"courses":[dict(r) for r in courses],"topics":[dict(r) for r in topics]}

    def search(self, terms, course_id=None, topic_id=None):
        with connect(self.path) as db:
            rows = db.execute("""SELECT d.id,d.title,d.description,d.file_type,c.course_name AS course,
                c.course_code FROM documents d JOIN courses c ON c.id=d.course_id
                WHERE d.approval_status='approved'
                AND (? IS NULL OR d.course_id=?)
                AND (? IS NULL OR EXISTS (SELECT 1 FROM document_topics dt
                    WHERE dt.document_id=d.id AND dt.topic_id=?))
                ORDER BY d.id""",(course_id,course_id,topic_id,topic_id)).fetchall()
            # Metadata fetched under one transaction and only for approved candidates.
            result = []
            for r in rows:
                topics = [t[0] for t in db.execute("""SELECT t.topic_name FROM document_topics dt
                    JOIN topics t ON t.id=dt.topic_id WHERE dt.document_id=? ORDER BY t.topic_name,t.id""",(r["id"],))]
                chunks = [c[0] for c in db.execute("""SELECT chunk_text FROM document_chunks
                    WHERE document_id=? ORDER BY chunk_index""",(r["id"],))]
                fields = [r["title"],r["description"] or "",r["course"]+" "+r["course_code"],
                          " ".join(topics)," ".join(chunks)]
                tokens = [set(words(field)) for field in fields]
                if not all(any(term in field for field in tokens) for term in terms):
                    continue
                score = sum(weight for term in terms for weight,field in zip(WEIGHTS,tokens)
                            if term in field)/(sum(WEIGHTS)*len(terms))
                # Snippet from original accented text. For long chunks, window around first match.
                candidates = [r["description"] or "", *chunks, r["title"],r["course"]," ".join(topics)]
                selected = max(candidates,key=lambda txt:len(set(words(txt)).intersection(terms)))
                positions = list(re.finditer(r"\S+",selected))
                first = next((i for i,m in enumerate(positions) if set(words(m.group())).intersection(terms)),0)
                start=max(0,first-8); end=min(len(positions),start+36)
                snippet=("…" if start else "")+" ".join(m.group() for m in positions[start:end])+("…" if end<len(positions) else "")
                result.append({"id":r["id"],"title":r["title"],"course":r["course"],"topics":topics,
                               "file_type":r["file_type"],"score":round(score,6),"snippet":snippet})
        result.sort(key=lambda r:(-r["score"],r["id"]))
        return result

def create_search_app(db_path=None, secret=None, postgres_dsn=None):
    path = Path(db_path or os.environ.get("SMART_STUDY_DB",DEFAULT_DB))
    key = secret or os.environ.get("SMART_STUDY_JWT_SECRET") or secrets.token_urlsafe(48)
    app = accounts.create_app(path,key)
    if postgres_dsn:
        from postgres_search import PostgresSearch
        backend = PostgresSearch(postgres_dsn)
        engine = "postgresql-fts"
    else:
        backend = SQLiteSearch(path)
        engine = "sqlite-keyword"
    security = HTTPBearer(auto_error=False)

    def student(creds: HTTPAuthorizationCredentials = Depends(security)):
        # Same signed claims and revocation contract as #16 (no duplicate account storage).
        if not creds or creds.scheme.lower()!="bearer":
            raise HTTPException(401,"Cần đăng nhập.")
        try:
            claims = jwt.decode(creds.credentials,key,algorithms=["HS256"],issuer="smart-study-account",
                                options={"require":["sub","ver","iat","exp","iss"]})
            uid = int(claims["sub"])
        except (jwt.InvalidTokenError, ValueError, TypeError, KeyError):
            raise HTTPException(401,"Phiên đăng nhập không hợp lệ hoặc hết hạn.")
        with connect(path) as db:
            row = db.execute("SELECT role,is_active,token_version FROM users WHERE id=?",(uid,)).fetchone()
        if not row or row["token_version"]!=claims["ver"]:
            raise HTTPException(401,"Phiên đã bị thu hồi.")
        if row["role"]!="student" or not row["is_active"]:
            raise HTTPException(403,"Chức năng chỉ dành cho sinh viên đang hoạt động.")
        return uid

    def response(data):
        return {"success":True,"data":data,"message":"OK"}

    @app.get("/search",response_class=HTMLResponse)
    def search_page():
        return HTMLResponse((ROOT/"index.html").read_text(encoding="utf-8"),headers={"Cache-Control":"no-store"})

    @app.get(PREFIX+"/search/keyword/facets")
    def facets(uid=Depends(student)):
        return response({**backend.facets(),"engine":engine})

    @app.get(PREFIX+"/search/keyword")
    @app.get("/api/search/keyword",include_in_schema=False) # WBS 4.3.1 legacy design path
    def keyword_search(q: str=Query(min_length=1,max_length=200),
                       course_id: int|None=Query(default=None,ge=1),
                       topic_id: int|None=Query(default=None,ge=1),
                       page: int=Query(default=1,ge=1,le=100000),
                       page_size: int=Query(default=10,ge=1,le=50),
                       uid=Depends(student)):
        terms=query_terms(q)
        rows=backend.search(terms,course_id,topic_id)
        start=(page-1)*page_size
        return response({"total":len(rows),"page":page,"page_size":page_size,
                         "items":rows[start:start+page_size],"engine":engine})
    return app

DEMO = [
    ("Chuẩn hóa cơ sở dữ liệu","Bài tập chuẩn hóa bảng và khóa ngoại.",1,1,"Phụ thuộc hàm, dạng chuẩn và thiết kế quan hệ.","approved"),
    ("Đại số quan hệ","Các phép chiếu, chọn và kết cơ bản.",1,1,"Thực hành phép kết bảng dữ liệu.","approved"),
    ("Lập trình Python căn bản","Biến, hàm và cấu trúc điều khiển.",2,2,"Ví dụ vòng lặp và danh sách trong Python.","approved"),
    ("Thiết kế API REST","Giao thức HTTP và giao diện máy chủ.",2,2,"FastAPI, JSON và xác thực truy cập tài nguyên.","approved"),
    ("Lập lịch dự án","Mạng công việc và quan hệ phụ thuộc.",3,3,"PERT, CPM, đường găng và thời gian dự trữ.","approved"),
    ("Ước lượng nguồn lực","Đánh giá năng lực nhân sự và thời gian.",3,3,"Ước lượng ba điểm PERT và phân bổ tải.","approved"),
    ("Cơ sở dữ liệu chưa duyệt","Chuẩn hóa dữ liệu đang chờ kiểm tra.",1,1,"Nội dung dùng kiểm tra không lộ tài liệu pending.","pending"),
    ("Tài liệu SQL bị từ chối","Chuẩn hóa dữ liệu chưa đạt.",1,1,"Không được xuất hiện ở kết quả.","rejected"),
    ("Tệp scan dữ liệu","Chuẩn hóa dữ liệu gắn cờ.",1,1,"Không được xuất hiện ở kết quả.","flagged"),
]

def seed_demo(path, uid):
    """Explicit demo only. Does not overwrite existing documents."""
    setup_schema(path)
    with connect(path) as db:
        if db.execute("SELECT 1 FROM documents LIMIT 1").fetchone():
            raise ValueError("CSDL đã có tài liệu; không ghi đè hoặc trộn dữ liệu demo.")
        if db.execute("SELECT 1 FROM courses LIMIT 1").fetchone() or db.execute("SELECT 1 FROM topics LIMIT 1").fetchone():
            raise ValueError("CSDL đã có danh mục; dùng CSDL demo mới.")
        db.executemany("INSERT INTO courses(id,course_code,course_name) VALUES(?,?,?)",
            [(1,"CSDL","Cơ sở dữ liệu"),(2,"LT","Lập trình"),(3,"QLDA","Quản lý dự án")])
        db.executemany("INSERT INTO topics(id,topic_name) VALUES(?,?)",
            [(1,"Cơ sở dữ liệu"),(2,"Lập trình"),(3,"Quản lý tiến độ")])
        now=datetime.now(timezone.utc).isoformat()
        for n,(title,desc,c,t,chunk,status) in enumerate(DEMO,1):
            db.execute("""INSERT INTO documents(id,title,description,file_path,file_type,file_size_bytes,
                course_id,uploader_id,approval_status,created_at,approved_at)
                VALUES(?,?,?,?,?,?,?,?,?,?,?)""",(n,title,desc,f"demo/metadata-only-{n}","pdf",0,c,uid,status,now,now if status=="approved" else None))
            db.execute("INSERT INTO document_topics VALUES(?,?)",(n,t))
            db.execute("INSERT INTO document_chunks(document_id,chunk_index,chunk_text,token_count) VALUES(?,?,?,?)",
                       (n,0,chunk,len(words(chunk))))

if __name__=="__main__":
    parser=argparse.ArgumentParser(description="Smart Study keyword search")
    parser.add_argument("--db",default=os.environ.get("SMART_STUDY_DB",str(DEFAULT_DB)))
    parser.add_argument("--port",type=int,default=8000)
    parser.add_argument("--seed-demo",action="store_true",help="Create sample catalogue and local demo student in a new database")
    opts=parser.parse_args()
    dsn=os.environ.get("SMART_STUDY_SEARCH_POSTGRES_DSN")
    app=create_search_app(opts.db,postgres_dsn=dsn)
    if opts.seed_demo:
        if dsn:
            parser.error("--seed-demo chỉ dùng bản SQLite.")
        if Path(opts.db).resolve()!=DEFAULT_DB.resolve():
            parser.error("Chỉ seed vào keyword_demo.sqlite3 mặc định; không seed vào DB dự án.")
        with connect(opts.db) as db:
            if any(db.execute(f"SELECT 1 FROM {table} LIMIT 1").fetchone() for table in ("users","documents","courses","topics")):
                parser.error("CSDL demo đã có dữ liệu; không ghi đè.")
        try:
            data=accounts.Registration(full_name="Sinh viên Demo",student_code="DEMO20",
                class_name="DEMO",email="demo20@example.test",password=getpass.getpass("Đặt mật khẩu thử nghiệm mới: "))
            user=app.state.add_user(data)
            seed_demo(opts.db,user["id"])
            print("Đã tạo 9 bản ghi metadata mẫu, 6 approved; đăng nhập DEMO20. Không có tệp PDF thật.")
        except (ValueError,HTTPException):
            parser.error("Không tạo được dữ liệu demo; kiểm tra mật khẩu hoặc CSDL.")
    else:
        import uvicorn
        uvicorn.run(app,host="127.0.0.1",port=opts.port)
