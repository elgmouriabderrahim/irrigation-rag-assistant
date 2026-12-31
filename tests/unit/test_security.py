import jwt
import pytest

from app.core import security


def test_password_hashing():
    hashed = security.hash_password("secret123")
    assert hashed != "secret123"
    assert security.verify_password("secret123", hashed)
    assert not security.verify_password("wrong", hashed)


def test_jwt():
    assert security.decode_token(security.create_token(7)) == 7
    with pytest.raises(jwt.InvalidTokenError):
        security.decode_token("bad.token.value")
