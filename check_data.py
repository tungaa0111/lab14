import csv
import re
import sys

EXPECTED_ROWS = 20
REQUIRED_FIELDS = ["name", "email", "age", "country", "role"]

def load_data(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))

def check_row_count(rows):
    if len(rows) != EXPECTED_ROWS:
        print(f"Алдаа: {len(rows)} мөр байна. 20 мөр байх ёстой.")
    else:
        print("OK: Мөрийн тоо 20 байна.")

def check_required_fields(rows):
    errors = []
    for i, row in enumerate(rows, start=2):
        for field in REQUIRED_FIELDS:
            if not row.get(field, "").strip():
                errors.append(f"{i}-р мөр: {field} хоосон байна.")
    return errors

def check_email(rows):
    errors = []
    seen = set()

    for i, row in enumerate(rows, start=2):
        email = row.get("email", "").strip()

        if email and not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
            errors.append(f"{i}-р мөр: email формат буруу ({email}).")

        if email:
            if email in seen:
                errors.append(f"{i}-р мөр: давхардсан email ({email}).")
            seen.add(email)

    return errors

def check_age(rows):
    errors = []
    for i, row in enumerate(rows, start=2):
        try:
            age = int(row.get("age", ""))
            if not 18 <= age <= 100:
                errors.append(f"{i}-р мөр: насны утга буруу ({age}).")
        except ValueError:
            errors.append(f"{i}-р мөр: нас бүхэл тоо биш.")
    return errors

def main():
    if len(sys.argv) != 2:
        print("Хэрэглээ: python check_data.py users.csv")
        sys.exit(1)

    rows = load_data(sys.argv[1])
    print("Нийт мөр:", len(rows))
    check_row_count(rows)

    errors = (
        check_required_fields(rows)
        + check_email(rows)
        + check_age(rows)
    )

    print("\nИлэрсэн асуудал:")
    if errors:
        for error in errors:
            print("-", error)
        print(f"\nНийт {len(errors)} асуудал илэрлээ.")
    else:
        print("Асуудал илэрсэнгүй.")

if __name__ == "__main__":
    main()
