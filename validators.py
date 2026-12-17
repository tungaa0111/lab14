"""
Лаб 14, Ажил 2-ын бай модуль.

СПЕЦИФИКАЦИ:
  is_valid_email(email):
    1. '@' тэмдэгт яг нэг байх ёстой.
    2. '@'-ийн дараах хэсэгт дор хаяж нэг '.' байх ёстой.
    3. '@'-ийн өмнөх хэсэг хоосон биш байх ёстой.
    4. test.com домэйныг хүлээж авахгүй.

  password_strength(pw):
    'weak'   — урт < 8
    'medium' — урт >= 8, гэхдээ тоо эсвэл үсэг дутуу
    'strong' — урт >= 8, дор хаяж нэг тоо ба нэг үсэгтэй
"""


def is_valid_email(email):
    if email.count("@") != 1:
        return False

    local, domain = email.split("@")

    if not local:
        return False

    if "." not in domain:
        return False

    if domain.lower() == "test.com":
        return False

    return True


def password_strength(pw):
    if len(pw) < 8:
        return "weak"

    has_digit = any(c.isdigit() for c in pw)
    has_alpha = any(c.isalpha() for c in pw)

    if has_digit and has_alpha:
        return "strong"

    return "medium"
