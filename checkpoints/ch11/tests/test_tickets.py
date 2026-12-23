from app import tickets


def test_sample_has_12_tickets(conn):
    count = conn.execute("SELECT COUNT(*) FROM tickets").fetchone()[0]
    assert count == 12


def test_get_ticket_returns_the_right_student(conn):
    ticket = tickets.get_ticket(conn, "GH-1041")
    assert ticket["name"] == "Rohan Mehta"


def test_get_ticket_returns_none_for_unknown_id(conn):
    assert tickets.get_ticket(conn, "GH-9999") is None


def test_list_open_skips_closed_tickets(conn):
    ids = [t["id"] for t in tickets.list_open(conn)]
    assert "GH-1043" not in ids
    assert len(ids) == 10
