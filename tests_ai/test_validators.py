import pytest

from validators import is_valid_email, password_strength


@pytest.mark.parametrize(
    "email",
    [
        "user@example.com",
        "a@b.co",
    ],
)
def test_valid_email_accepts_correct_addresses(email):
    assert is_valid_email(email) is True


@pytest.mark.parametrize(
    "email",
    [
        "userexample.com",
        "user@@example.com",
        "user@example",
        "@example.com",
        "user@test.com",
    ],
)
def test_invalid_email_is_rejected(email):
    assert is_valid_email(email) is False


def test_password_shorter_than_8_is_weak():
    assert password_strength("abc1234") == "weak"


def test_password_with_8_characters_and_letters_and_digits_is_strong():
    assert password_strength("abc12345") == "strong"


def test_password_with_8_characters_but_without_digit_is_medium():
    assert password_strength("abcdefgh") == "medium"


def test_password_with_8_characters_but_without_letter_is_medium():
    assert password_strength("12345678") == "medium"
