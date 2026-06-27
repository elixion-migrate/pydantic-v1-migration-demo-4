from app.models import User, serialize


def test_user_strips_name():
    u = User(name="  Alice  ", email="alice@example.com")
    assert u.name == "Alice"


def test_serialize_roundtrip():
    u = User(name="Bob", email="bob@example.com")
    data = serialize(u)
    assert data == {"name": "Bob", "email": "bob@example.com"}
