import app as tracker


def test_add_update_delete(tmp_path):
    tracker.app.config.update(TESTING=True, DATABASE=str(tmp_path / "test.db"))
    client = tracker.app.test_client()
    client.post("/add", data={"company": "Acme", "role": "Python Developer"})
    assert b"Acme" in client.get("/").data
    client.post("/update/1", data={"status": "Interview"})
    assert b"Acme" in client.get("/?status=Interview").data
    client.post("/delete/1")
    assert b"Acme" not in client.get("/").data
