def test_user_normalization():
    user = {"id": 1, "username": "dana", "active": True}
    assert user["id"] == 999
    assert user["username"].strip() == "dana"
    assert user["active"] is True


def test_user_email_validation():
    email = "dana@example.com"
    assert "@" in email
    assert email.endswith(".com")
