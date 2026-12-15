import unittest
from fastapi.testclient import TestClient
from innovate360.app import app
class API(unittest.TestCase):
    def setUp(self):self.c=TestClient(app)
    def test_health(self):self.assertEqual(self.c.get("/health").json()["status"],"ok")
    def test_index(self):self.assertIn("MSME Innovate360",self.c.get("/").text)
    def test_framework(self):self.assertEqual(len(self.c.get("/api/framework").json()["items"]),24)
    def test_assessment(self):
        r=self.c.post("/api/assess",json={"enterprise":"Test","answers":[{"id":"L1","score":2}]});self.assertEqual(r.status_code,200);self.assertIsNone(r.json()["assessment"]["score"])
    def test_bad_input(self):
        self.assertEqual(self.c.post("/api/assess",json={"enterprise":"x","answers":[{"id":"L1","score":9}]}).status_code,422)
    def test_match(self):self.assertEqual(self.c.post("/api/match",json={"text":"data quality checks"}).status_code,200)
    def test_large_request(self):
        self.assertEqual(self.c.post("/api/match",json={"text":"a"*130001}).status_code,413)
    def test_no_cache(self):self.assertEqual(self.c.get("/api/framework").headers["cache-control"],"no-store")
