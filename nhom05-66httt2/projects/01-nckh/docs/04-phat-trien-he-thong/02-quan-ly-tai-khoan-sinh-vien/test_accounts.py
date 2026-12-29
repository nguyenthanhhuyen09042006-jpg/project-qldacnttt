"""Run: python -m unittest -v test_accounts.py"""
import os
import sqlite3
import tempfile
import unittest
from pathlib import Path

from fastapi.testclient import TestClient
from app import create_app, Registration

class AccountsTest(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.addCleanup(self.folder.cleanup)
        self.db = Path(self.folder.name) / "test.sqlite3"
        self.key = "isolated-test-key-not-for-deployment-" * 2
        self.app = create_app(self.db,self.key)
        self.client = TestClient(self.app)
        self.user = {"full_name":"Sinh viên thử nghiệm","email":"student@example.test",
            "student_code":"TEST01","class_name":"66HTTT2","password":"DemoPass123!"}
        self.admin = {"full_name":"Admin thử nghiệm","email":"admin@example.test",
            "student_code":"ADMIN01","class_name":"Admin","password":"AdminPass123!"}
        self.uid = self.client.post("/api/v1/auth/register",json=self.user).json()["data"]["id"]
    def login(self, login=None, password=None):
        return self.client.post("/api/v1/auth/login",json={"login":login or self.user["email"],
            "password":password or self.user["password"]})
    def headers(self, login=None, password=None):
        token=self.login(login,password).json()["data"]["access_token"]
        return {"Authorization":"Bearer "+token}
    def test_01_profile_read_and_password_hash(self):
        res=self.client.get("/api/v1/users/me",headers=self.headers())
        self.assertEqual(res.status_code,200); self.assertEqual(res.json()["data"]["student_code"],"TEST01")
        self.assertNotIn("password_hash",res.json()["data"])
        with sqlite3.connect(self.db) as db:
            stored=db.execute("select password_hash from users where id=?",(self.uid,)).fetchone()[0]
        self.assertTrue(stored.startswith(("$2a$","$2b$","$2y$"))); self.assertNotEqual(stored,self.user["password"])
    def test_02_profile_update_persists_after_restart(self):
        fields={"full_name":"Tên mới","student_code":"TEST02","class_name":"66HTTT3"}
        r=self.client.put("/api/v1/users/me",headers=self.headers(),json=fields)
        self.assertEqual(r.status_code,200)
        second=TestClient(create_app(self.db,self.key))
        token=second.post("/api/v1/auth/login",json={"login":"TEST02","password":self.user["password"]}).json()["data"]["access_token"]
        self.assertEqual(second.get("/api/v1/users/me",headers={"Authorization":"Bearer "+token}).json()["data"]["class_name"],"66HTTT3")
    def test_03_invalid_profile_and_privilege_fields(self):
        h=self.headers()
        invalid={"full_name":" ","student_code":"CODE!","class_name":" "}
        self.assertEqual(self.client.put("/api/v1/users/me",headers=h,json=invalid).status_code,422)
        valid={"full_name":"Name","student_code":"TEST01","class_name":"66HTTT2","role":"admin","is_active":False}
        self.assertEqual(self.client.put("/api/v1/users/me",headers=h,json=valid).status_code,422)
        self.assertEqual(self.client.get("/api/v1/users/me",headers=h).json()["data"]["role"],"student")
    def test_04_duplicate_email_and_student_code(self):
        self.assertEqual(self.client.post("/api/v1/auth/register",json=self.user).status_code,409)
        self.client.post("/api/v1/auth/register",json={**self.user,"email":"other@example.test","student_code":"TEST02"})
        self.assertEqual(self.client.put("/api/v1/users/me",headers=self.headers(),json={"full_name":"New","student_code":"TEST02","class_name":"Class"}).status_code,409)
    def test_05_password_change_and_token_revocation(self):
        h=self.headers()
        r=self.client.put("/api/v1/users/me/password",headers=h,json={"old_password":self.user["password"],"new_password":"NewPass123!"})
        self.assertEqual(r.status_code,200)
        self.assertEqual(self.client.get("/api/v1/users/me",headers=h).status_code,401)
        self.assertEqual(self.login().status_code,401)
        self.assertEqual(self.login(password="NewPass123!").status_code,200)
    def test_06_wrong_old_and_short_password(self):
        h=self.headers()
        self.assertEqual(self.client.put("/api/v1/users/me/password",headers=h,json={"old_password":"wrongpass","new_password":"NewPass123!"}).status_code,400)
        self.assertEqual(self.client.put("/api/v1/users/me/password",headers=h,json={"old_password":self.user["password"],"new_password":"short"}).status_code,422)
        self.assertEqual(self.login().status_code,200)
    def test_07_authentication_required_and_student_cannot_lock(self):
        self.assertEqual(self.client.get("/api/v1/users/me").status_code,401)
        self.assertEqual(self.client.get("/api/v1/users/me",headers={"Authorization":"Bearer invalid"}).status_code,401)
        self.assertEqual(self.client.patch(f"/api/v1/admin/users/{self.uid}",headers=self.headers(),json={"is_active":False}).status_code,403)
    def test_08_admin_locks_and_reactivates(self):
        self.app.state.add_user(Registration(**self.admin),"admin")
        ah=self.headers(self.admin["email"],self.admin["password"]); sh=self.headers()
        route=f"/api/v1/admin/users/{self.uid}"
        self.assertEqual(self.client.patch(route,headers=ah,json={"is_active":False}).status_code,200)
        self.assertEqual(self.login().status_code,403)
        self.assertEqual(self.client.get("/api/v1/users/me",headers=sh).status_code,403)
        self.assertEqual(self.client.patch(route,headers=ah,json={"is_active":True}).status_code,200)
        self.assertEqual(self.client.get("/api/v1/users/me",headers=sh).status_code,401)
        self.assertEqual(self.login().status_code,200)
    def test_09_logout_revokes_token(self):
        h=self.headers()
        self.assertEqual(self.client.post("/api/v1/auth/logout",headers=h).status_code,200)
        self.assertEqual(self.client.get("/api/v1/users/me",headers=h).status_code,401)
    def test_10_profile_isolation_and_html(self):
        other={**self.user,"email":"other@example.test","student_code":"OTHER"}
        self.client.post("/api/v1/auth/register",json=other)
        h=self.headers(other["email"])
        self.client.put("/api/v1/users/me",headers=h,json={"full_name":"Other","student_code":"OTHER","class_name":"Class"})
        self.assertEqual(self.client.get("/api/v1/users/me",headers=self.headers()).json()["data"]["full_name"],self.user["full_name"])
        page=self.client.get("/")
        self.assertEqual(page.status_code,200);self.assertIn("Quản lý tài khoản sinh viên",page.text)

if __name__=="__main__":
    unittest.main()
