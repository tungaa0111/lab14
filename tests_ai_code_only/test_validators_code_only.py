import pytest

from validators import is_valid_email, password_strength


@pytest.mark.parametrize(
    "email",
    [
        "user@example.com",
        "a@b.co",
        "name@sub.domain.org",
    ],
)
def test_email_accepts_addresses_with_at_and_domain_dot(email):
    assert is_valid_email(email) is True


@pytest.mark.parametrize(
    "email",
    [
        "userexample.com",
        "user@@example.com",
        "@example.com",
        "user@example",
        "user@test.com",
    ],
)
def test_email_rejects_invalid_addresses(email):
    assert is_valid_email(email) is False


@pytest.mark.parametrize(
    "password, expected",
    [
        ("abc1234", "weak"),
        ("abcdefgh", "medium"),
        ("12345678", "medium"),
        ("abc12345", "strong"),
        ("A1b2C3d4", "strong"),
    ],
)
def test_password_strength(password, expected):
    assert password_strength(password) == expected
