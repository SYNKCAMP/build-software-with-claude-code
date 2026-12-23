from app import cli, config, tickets


def _new(ticket_id, created, **extra):
    return {
        "id": ticket_id,
        "name": "Test Student",
        "topic": "Fees",
        "message": "Hello",
        "created": created,
        **extra,
    }


def test_gh_1046_is_a_duplicate_of_gh_1041(conn):
    assert tickets.get_ticket(conn, "GH-1046")["duplicate_of"] == "GH-1041"


def test_gh_1041_is_not_a_duplicate(conn):
    assert tickets.get_ticket(conn, "GH-1041")["duplicate_of"] is None


def test_ticket_8_days_later_is_not_a_duplicate(conn):
    tickets.add_ticket(conn, _new("GH-9001", "2026-12-01"))
    tickets.add_ticket(conn, _new("GH-9002", "2026-12-09"))
    assert tickets.get_ticket(conn, "GH-9002")["duplicate_of"] is None


def test_match_with_only_a_closed_ticket_is_not_a_duplicate(conn):
    tickets.add_ticket(conn, _new("GH-9001", "2026-12-01", status="closed"))
    tickets.add_ticket(conn, _new("GH-9002", "2026-12-04"))
    assert tickets.get_ticket(conn, "GH-9002")["duplicate_of"] is None


def test_show_prints_duplicate_line(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(config, "DB_PATH", tmp_path / "show.db")
    assert cli.main(["show", "GH-1046"]) == 0
    assert "Duplicate of GH-1041" in capsys.readouterr().out.splitlines()
