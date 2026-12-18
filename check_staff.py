#!/usr/bin/env python3
"""Лаб 14, Ажил 5: ажилтны өгөгдлийн чанарыг шалгах."""

import csv
import re
import sys
from collections import Counter
from datetime import date

AS_OF = date(2026, 9, 1)
OLD_DATE = date(2024, 9, 1)

REQUIRED = [
    "staff_id", "lastname", "firstname", "unit_id", "unit_name",
    "job_title", "education", "email", "hire_date", "updated_at"
]

JOB_TITLES = {
    "Профессор", "Дэд профессор", "Ахлах багш", "Багш",
    "Туслах багш", "Мэргэжилтэн", "Ахлах мэргэжилтэн",
    "Нягтлан бодогч", "Номын санч", "Инженер", "Менежер"
}

EDUCATIONS = {"Бакалавр", "Магистр", "Доктор"}

PLACEHOLDERS = {"", "-", "0", "мэдээлэл байхгүй", "мэдээлэл байхгvй"}


def load(path):
    """CSV файлыг мөрийн дугаар болон dictionary хэлбэрээр уншина."""
    with open(path, encoding="utf-8-sig", newline="") as f:
        return [
            (n, r)
            for n, r in enumerate(csv.DictReader(f), start=2)
        ]


def missing(value):
    """Хоосон болон орлуулагч утгыг шалгана."""
    return value.strip().lower() in PLACEHOLDERS


def parse_date(value):
    """YYYY-MM-DD хэлбэрийн бодит огноог буцаана."""
    try:
        result = date.fromisoformat(value)
        if result.isoformat() == value:
            return result
    except ValueError:
        pass
    return None


def check_uniqueness(rows):
    found = []
    seen_rows = set()
    seen_ids = {}

    for n, r in rows:
        key = tuple(r.values())

        if key in seen_rows:
            found.append((n, "U1 яг ижил мөр"))
        seen_rows.add(key)

        staff_id = r["staff_id"]
        person = (r["lastname"], r["firstname"])

        if staff_id in seen_ids and seen_ids[staff_id] != person:
            found.append((n, "U2 staff_id өөр хүнд давхар олгогдсон"))
        elif staff_id not in seen_ids:
            seen_ids[staff_id] = person

    return found


def check_completeness(rows):
    found = []

    for n, r in rows:
        # Заавал бөглөх талбаруудын хоосон болон орлуулагч утга.
        for field in REQUIRED:
            if missing(r[field]):
                found.append((n, f"C1 {field} утга дутуу"))

        # Optional талбар боловч орлуулагч утга бичсэн бол
        # Completeness зөрчил гэж тооцно. Хоосон байж болно.
        for field in ("room", "ext_phone"):
            if r[field].strip() and missing(r[field]):
                found.append((n, f"C2 {field} орлуулагч утгатай"))

    return found


def check_validity(rows):
    found = []

    for n, r in rows:
        if not missing(r["staff_id"]):
            if not re.fullmatch(r"S\d{5}", r["staff_id"]):
                found.append((n, "V1 staff_id формат буруу"))

        if not missing(r["email"]):
            email = r["email"]
            if email.count("@") != 1 or not re.fullmatch(
                r"[^@\s@]+@[^@\s@.]+(?:\.[^@\s@.]+)+", email
            ):
                found.append((n, "V2 email формат буруу"))

        for field in ("hire_date", "updated_at"):
            if not missing(r[field]):
                parsed = parse_date(r[field])
                if parsed is None:
                    found.append((n, f"V3 {field} огнооны формат буруу"))
                elif field == "hire_date" and parsed > AS_OF:
                    found.append((n, "V4 hire_date ирээдүйн огноо"))

        if not missing(r["ext_phone"]):
            if not re.fullmatch(r"\d{4}", r["ext_phone"]):
                found.append((n, "V5 ext_phone формат буруу"))

        if not missing(r["room"]):
            if not re.fullmatch(r"\d{3}[а-яё]?", r["room"]):
                found.append((n, "V6 room формат буруу"))

    return found


def check_consistency(rows):
    found = []

    for n, r in rows:
        for field in ("lastname", "firstname"):
            value = r[field]

            if missing(value):
                continue

            if value != value.strip() or "  " in value:
                found.append((n, f"S1 {field} илүү зайтай"))

            if not re.fullmatch(r"[А-ЯӨҮЁа-яөүё-]+", value):
                found.append((n, f"S2 {field} кирилл бичлэгийн дүрэм зөрчсөн"))

        if not missing(r["job_title"]) and r["job_title"] not in JOB_TITLES:
            found.append((n, "S3 job_title жагсаалтад байхгүй"))

        if not missing(r["education"]) and r["education"] not in EDUCATIONS:
            found.append((n, "S4 education жагсаалтад байхгүй"))

    return found


def check_accuracy(rows, units):
    found = []

    for n, r in rows:
        unit_id = r["unit_id"]
        unit_name = r["unit_name"]

        if missing(unit_id):
            continue

        if unit_id not in units:
            found.append((n, "A1 unit_id лавлахад байхгүй"))
        elif not missing(unit_name) and units[unit_id] != unit_name:
            found.append((n, "A2 unit_name лавлахтай таарахгүй"))

    return found


def check_timeliness(rows):
    found = []

    for n, r in rows:
        if missing(r["updated_at"]):
            continue

        updated = parse_date(r["updated_at"])

        # Буруу огноог Validity хэмжүүр шалгана.
        if updated is not None and updated < OLD_DATE:
            found.append((n, "T1 updated_at хуучирсан"))

    return found


def k_anonymity(rows, qi=("unit_id", "job_title", "education")):
    """Ганцхан мөртэй хагас таниулагчийн бүлгүүдийг олно."""
    counts = Counter(
        tuple(r[field] for field in qi)
        for _, r in rows
    )

    return [
        n for n, r in rows
        if counts[tuple(r[field] for field in qi)] == 1
    ]


DIMENSIONS = [
    ("Uniqueness", check_uniqueness),
    ("Completeness", check_completeness),
    ("Validity", check_validity),
    ("Consistency", check_consistency),
    ("Accuracy", check_accuracy),
    ("Timeliness", check_timeliness),
]


def run(staff_path, units_path):
    rows = load(staff_path)
    units = {r["unit_id"]: r["unit_name"] for _, r in load(units_path)}

    total = len(rows)
    summary = {}

    for dim, fn in DIMENSIONS:
        found = fn(rows, units) if dim == "Accuracy" else fn(rows)

        print(f"\n== {dim} ==")
        for n, why in found:
            print(f"  Мөр {n}: {why}")

        summary[dim] = len({n for n, _ in found})

    print(f"\nДҮГНЭЛТ (нийт {total} мөр)")
    print(f"{'Хэмжүүр':<14}{'Зөрчилтэй мөр':>15}{'Оноо':>9}")

    for dim, _ in DIMENSIONS:
        bad = summary[dim]
        score = 100 * (total - bad) / total
        print(f"{dim:<14}{bad:>15}{score:>8.1f}%")

    print(
        "\nk-anonymity (unit_id, job_title, education): "
        f"ганц таарах (k=1) мөр — {len(k_anonymity(rows))}"
    )

    return summary


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Хэрэглээ: python check_staff.py staff.csv units.csv")

    run(sys.argv[1], sys.argv[2])
