"""Integration tests for the original WSGI entry point and SQLite backup."""
import io
import json
from pathlib import Path
import sqlite3
import tempfile
import unittest
from unittest.mock import patch
from wsgiref.util import setup_testing_defaults

import app


class DailyTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / "projects.db"
        settings = patch.multiple(app, DB_PATH=str(self.path), ON_VERCEL=False, _init_done=False)
        settings.start()
        self.addCleanup(settings.stop)
        env = patch.dict(app.os.environ, {"PM_PASSWORD": ""})
        env.start()
        self.addCleanup(env.stop)
        # Recreate the legacy schema with an existing project before the new app starts.
        before, tail = app.SCHEMA.split("CREATE TABLE IF NOT EXISTS daily_entries", 1)
        indexes = tail[tail.index("CREATE INDEX IF NOT EXISTS idx_stages_project"):]
        with sqlite3.connect(self.path) as conn:
            conn.executescript(before + indexes)
            conn.execute("INSERT INTO projects(title,created_at,updated_at) VALUES (?,?,?)",
                         ("پروژهٔ قبلی", "2026-01-01", "2026-01-01"))

    def request(self, method, path, body=None, cookie="", query=""):
        raw = json.dumps(body).encode() if body is not None else b""
        environ = {}
        setup_testing_defaults(environ)
        environ.update(REQUEST_METHOD=method, PATH_INFO=path, CONTENT_LENGTH=str(len(raw)),
                       CONTENT_TYPE="application/json", HTTP_COOKIE=cookie, QUERY_STRING=query)
        environ["wsgi.input"] = io.BytesIO(raw)
        result = []
        data = b"".join(app.application(environ, lambda status, headers: result.append((status, headers))))
        status, headers = result[0]
        if dict(headers)["Content-Type"].startswith("application/json"):
            data = json.loads(data)
        return int(status[:3]), data

    def entry(self, title="Atomic Habits", amount=12, ref="", day="2026-12-09"):
        return dict(day=day, title=title, amount=amount, notes="یادداشت", ref=ref)

    def test_existing_database_page_and_backup(self):
        status, page = self.request("GET", "/")
        self.assertEqual(status, 200)
        for section in ("projects-pane", "english-pane", "habits-pane"):
            self.assertIn(('id="' + section + '"').encode(), page)
        self.assertEqual(self.request("GET", "/api/projects")[1][0]["title"], "پروژهٔ قبلی")
        self.assertEqual(self.request("POST", "/api/daily/reading", self.entry())[0], 200)
        status, data = self.request("GET", "/backup")
        self.assertEqual(status, 200)
        backup = self.path.with_name("copy.db")
        backup.write_bytes(data)
        with sqlite3.connect(backup) as conn:
            self.assertEqual(conn.execute("SELECT COUNT(*) FROM projects").fetchone()[0], 1)
            self.assertEqual(conn.execute("SELECT title,amount FROM daily_entries").fetchone(),
                             ("Atomic Habits", 12))

    def test_save_reload_edit_delete_and_isolation(self):
        for kind, title, amount, ref in [("english", "Verb patterns", 60, "patterns"),
                                        ("exercise", "Pull-ups", 20, ""),
                                        ("reading", "Atomic Habits", 12, "")]:
            url = "/api/daily/" + kind
            status, created = self.request("POST", url, self.entry(title, amount, ref))
            self.assertEqual(status, 200)
            self.assertEqual(self.request("GET", url)[1]["entries"][0]["title"], title)
            row = url + "/" + str(created["id"])
            self.assertEqual(self.request("PUT", row, self.entry(title, amount + 1, ref))[0], 200)
            self.assertEqual(self.request("GET", url)[1]["entries"][0]["amount"], amount + 1)
            other = "/api/daily/" + ("reading" if kind != "reading" else "english")
            self.assertEqual(self.request("DELETE", other + "/" + str(created["id"]))[0], 400)
            self.assertEqual(self.request("DELETE", row)[0], 200)
            self.assertEqual(self.request("GET", url)[1]["entries"], [])

    def test_vercel_sync_hooks_with_fake_blob(self):
        # Exercise the WSGI wrapper, without touching any live deployment or Blob.
        remote = self.path.read_bytes()

        def pull():
            self.path.write_bytes(remote)
            return True

        def push():
            nonlocal remote
            remote = self.path.read_bytes()

        with patch.multiple(app, ON_VERCEL=True, blob_pull=pull, blob_push=push, blob_token=lambda: "test"), \
                patch.dict(app.os.environ, {"PM_PASSWORD": "A-test-only-password"}):
            cookie = app.SESSION_COOKIE + "=" + app.make_session()
            self.assertEqual(self.request("POST", "/api/index",
                                          self.entry("Romanian deadlift", 20),
                                          cookie=cookie, query="__path=%2Fapi%2Fdaily%2Fexercise")[0], 200)
            self.path.unlink()
            app._init_done = False
            status, state = self.request("GET", "/api/index", cookie=cookie,
                                         query="__path=%2Fapi%2Fdaily%2Fexercise")
            self.assertEqual(status, 200)
            self.assertEqual(state["entries"][0]["amount"], 20)
            self.assertEqual(len(self.request("GET", "/api/projects", cookie=cookie)[1]), 1)

    def test_validation_auth_and_vercel_path(self):
        for entry in (self.entry(day="2026-02-31"), self.entry(amount=-1),
                      self.entry(amount=2.5), self.entry(amount=10001),
                      self.entry(title=" "), self.entry(amount=1, ref="skip")):
            self.assertEqual(self.request("POST", "/api/daily/reading", entry)[0], 400)
        for _ in range(2):
            self.assertEqual(self.request("POST", "/api/daily/reading",
                                          self.entry("مطالعه نکردم", 0, "skip"))[0], 200)
        self.assertEqual(len(self.request("GET", "/api/index", query="__path=%2Fapi%2Fdaily%2Freading")[1]["entries"]), 1)
        with patch.dict(app.os.environ, {"PM_PASSWORD": "A-test-only-password"}):
            self.assertEqual(self.request("GET", "/api/daily/reading")[0], 401)
            self.assertEqual(self.request("GET", "/api/daily/reading", cookie=app.SESSION_COOKIE + "=" + app.make_session())[0], 200)


if __name__ == "__main__":
    unittest.main()
