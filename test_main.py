import sqlite3

from fastapi.testclient import TestClient

import main
from main import app

client = TestClient(app)


def test_shorten_and_redirect():
    r = client.post("/shorten", json={"url": "https://example.com"})
    assert r.status_code == 200
    code = r.json()["code"]
    assert code
    r2 = client.get(f"/{code}", follow_redirects=False)
    assert r2.status_code == 307
    assert r2.headers["location"] == "https://example.com"


def test_rejects_bad_url():
    r = client.post("/shorten", json={"url": "ftp://nope"})
    assert r.status_code == 400


def test_unknown_code_404():
    r = client.get("/does-not-exist", follow_redirects=False)
    assert r.status_code == 404


def _shorten(url: str) -> str:
    r = client.post("/shorten", json={"url": url})
    assert r.status_code == 200
    return r.json()["code"]


def test_new_link_starts_with_zero_clicks():
    code = _shorten("https://example.com/new")
    r = client.get(f"/stats/{code}")
    assert r.status_code == 200
    assert r.json() == {"url": "https://example.com/new", "clicks": 0}


def test_each_visit_increments_clicks():
    code = _shorten("https://example.com/visits")
    for _ in range(3):
        r = client.get(f"/{code}", follow_redirects=False)
        assert r.status_code == 307
    r = client.get(f"/stats/{code}")
    assert r.json()["clicks"] == 3


def test_visits_to_other_links_do_not_count():
    code_a = _shorten("https://example.com/a")
    code_b = _shorten("https://example.com/b")
    client.get(f"/{code_b}", follow_redirects=False)
    assert client.get(f"/stats/{code_a}").json()["clicks"] == 0
    assert client.get(f"/stats/{code_b}").json()["clicks"] == 1


def test_unknown_code_visit_leaves_other_counts_unchanged():
    code = _shorten("https://example.com/unchanged")
    client.get(f"/{code}", follow_redirects=False)
    r = client.get("/no-such-code", follow_redirects=False)
    assert r.status_code == 404
    assert client.get(f"/stats/{code}").json()["clicks"] == 1


def test_migration_adds_clicks_to_old_database(tmp_path, monkeypatch):
    old_db = tmp_path / "old.db"
    conn = sqlite3.connect(old_db)
    conn.execute(
        "CREATE TABLE links (id INTEGER PRIMARY KEY AUTOINCREMENT, code TEXT UNIQUE, url TEXT NOT NULL)"
    )
    conn.execute("INSERT INTO links (code, url) VALUES ('old1', 'https://example.com/old')")
    conn.commit()
    conn.close()

    monkeypatch.setattr(main, "DB_PATH", old_db)
    main.init_db()
    main.init_db()  # running the migration twice must be safe

    r = client.get("/stats/old1")
    assert r.status_code == 200
    assert r.json() == {"url": "https://example.com/old", "clicks": 0}
    assert client.get("/old1", follow_redirects=False).status_code == 307
    assert client.get("/stats/old1").json()["clicks"] == 1


def test_stats_unknown_code_404():
    r = client.get("/stats/nope-nope")
    assert r.status_code == 404
