"""API/SQLite integration tests. All documents and accounts are synthetic."""
import sqlite3
import tempfile
import unittest
from pathlib import Path
from fastapi.testclient import TestClient
from app_search import create_search_app, seed_demo, words, DEMO

class KeywordTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp=tempfile.TemporaryDirectory()
        cls.db=Path(cls.tmp.name)/"tests.sqlite3"
        cls.app=create_search_app(cls.db,"isolated-test-key-not-for-production-"*2)
        cls.client=TestClient(cls.app)
        cls.user={"full_name":"Sinh viên Test","email":"test@example.test","student_code":"TEST20",
                   "class_name":"DEMO","password":"TemporaryPass123!"}
        res=cls.client.post("/api/v1/auth/register",json=cls.user)
        assert res.status_code==201,res.text
        cls.uid=res.json()["data"]["id"]
        seed_demo(cls.db,cls.uid)
    @classmethod
    def tearDownClass(cls):
        cls.client.close();cls.tmp.cleanup()

    def auth(self):
        r=self.client.post("/api/v1/auth/login",json={"login":self.user["student_code"],"password":self.user["password"]})
        return {"Authorization":"Bearer "+r.json()["data"]["access_token"]}
    def search(self,q,headers=None,**params):
        return self.client.get("/api/v1/search/keyword",params={"q":q,**params},headers=self.auth() if headers is None else headers)
    def items(self,q,**params):
        r=self.search(q,**params);self.assertEqual(r.status_code,200,r.text);return r.json()["data"]["items"]

    def test_01_accented_and_unaccented(self):
        a=self.items("chuẩn hóa"); b=self.items("CHUAN HOA")
        self.assertEqual([1],[k["id"] for k in a]);self.assertEqual(a,b)
        self.assertEqual(words("ĐẠI SỐ"),["dai","so"])
    def test_02_title_and_description(self):
        self.assertEqual([2],[x["id"] for x in self.items("đại số")])
        self.assertEqual([4],[x["id"] for x in self.items("giao thức HTTP")])
    def test_03_extracted_content(self):
        rows=self.items("phụ thuộc hàm")
        self.assertEqual([1],[x["id"] for x in rows]);self.assertIn("Phụ thuộc hàm",rows[0]["snippet"])
    def test_04_course_and_topic(self):
        self.assertEqual({1,2},{x["id"] for x in self.items("cơ sở dữ liệu",course_id=1,topic_id=1)})
        self.assertEqual([],self.items("Python",course_id=1))
        self.assertEqual([],self.items("PERT",topic_id=1))
    def test_05_approved_only(self):
        self.assertEqual([1],[x["id"] for x in self.items("chuẩn hóa")])
        self.assertTrue(all(x["id"]<=6 for x in self.items("dữ liệu")))
    def test_06_empty_results(self):
        r=self.search("khongcotailieu");self.assertEqual(r.status_code,200)
        d=r.json()["data"];self.assertEqual((d["total"],d["items"]),(0,[]))
    def test_07_invalid_queries(self):
        for q in ("","   ","!!!","x"*201," ".join("word"+str(i) for i in range(21))):
            with self.subTest(q=q):self.assertEqual(self.search(q).status_code,422)
    def test_08_injection_literal(self):
        self.assertEqual([],self.items("x' OR 1=1 --"))
        self.assertEqual([1],[x["id"] for x in self.items("chuẩn hóa")])
    def test_09_pagination_and_stability(self):
        h=self.auth()
        params={"q":"lập trình","page_size":1}
        a=self.client.get("/api/v1/search/keyword",params={**params,"page":1},headers=h).json()["data"]
        b=self.client.get("/api/v1/search/keyword",params={**params,"page":2},headers=h).json()["data"]
        c=self.client.get("/api/v1/search/keyword",params={**params,"page":99},headers=h).json()["data"]
        self.assertEqual(a["total"],2);self.assertNotEqual(a["items"][0]["id"],b["items"][0]["id"]);self.assertEqual(c["items"],[])
        self.assertEqual(self.search("x",page_size=51).status_code,422)
        self.assertEqual(self.search("x",page=0).status_code,422)
    def test_10_scores_sort_and_fields(self):
        rows=self.items("lập trình")
        self.assertEqual(3,rows[0]["id"])
        self.assertTrue(all(0<=r["score"]<=1 for r in rows))
        self.assertEqual(sorted([r["score"] for r in rows],reverse=True),[r["score"] for r in rows])
        self.assertTrue(all("file_path" not in r and "uploader_id" not in r for r in rows))
    def test_11_authentication_and_revoked_token(self):
        self.assertEqual(self.search("Python",headers={}).status_code,401)
        self.assertEqual(self.search("Python",headers={"Authorization":"Bearer invalid"}).status_code,401)
        h=self.auth();self.client.post("/api/v1/auth/logout",headers=h)
        self.assertEqual(self.search("Python",headers=h).status_code,401)
    def test_12_facets_and_html(self):
        r=self.client.get("/api/v1/search/keyword/facets",headers=self.auth())
        self.assertEqual(200,r.status_code);self.assertEqual(3,len(r.json()["data"]["courses"]))
        page=self.client.get("/search");self.assertEqual(200,page.status_code);self.assertIn("Tìm kiếm tài liệu học tập",page.text)
    def test_13_db_updates_reflected(self):
        with sqlite3.connect(self.db) as db:
            db.execute("UPDATE documents SET approval_status='pending' WHERE id=1")
        try:self.assertEqual([],self.items("chuẩn hóa"))
        finally:
            with sqlite3.connect(self.db) as db:db.execute("UPDATE documents SET approval_status='approved' WHERE id=1")
        self.assertEqual([1],[x["id"] for x in self.items("chuẩn hóa")])
    def test_14_versioned_and_legacy_api(self):
        h=self.auth();a=self.search("Python",headers=h)
        b=self.client.get("/api/search/keyword",params={"q":"Python"},headers=h)
        self.assertEqual(a.json(),b.json())
    def test_15_locked_account(self):
        h=self.auth()
        with sqlite3.connect(self.db) as db:db.execute("UPDATE users SET is_active=0 WHERE id=?",(self.uid,))
        try:self.assertEqual(self.search("Python",headers=h).status_code,403)
        finally:
            with sqlite3.connect(self.db) as db:db.execute("UPDATE users SET is_active=1 WHERE id=?",(self.uid,))

if __name__=="__main__":unittest.main()
