import pytest

from app import tickets


@pytest.fixture
def conn(tmp_path):
    """A fresh database with the 12 sample tickets, in a temporary folder."""
    connection = tickets.connect(tmp_path / "test.db")
    yield connection
    connection.close()
