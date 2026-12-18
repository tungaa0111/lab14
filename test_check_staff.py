from check_staff import (
    check_uniqueness,
    check_completeness,
    check_validity,
    check_consistency,
    check_accuracy,
    check_timeliness,
    k_anonymity,
)


def row(**kw):
    """Бүх шаардлагыг хангасан цэвэр жишээ мөр."""
    base = {
        "staff_id": "S10001",
        "lastname": "Бат",
        "firstname": "Болд",
        "unit_id": "U01",
        "unit_name": "Компьютерийн ухааны тэнхим",
        "job_title": "Багш",
        "education": "Магистр",
        "email": "bold.b@example.edu",
        "ext_phone": "1234",
        "room": "304",
        "hire_date": "2015-09-01",
        "updated_at": "2026-03-01",
    }
    base.update(kw)
    return base


def rows_of(*dicts):
    return [(n, d) for n, d in enumerate(dicts, start=2)]


# 1. Uniqueness

def test_u1_exact_duplicate_is_found():
    assert [n for n, _ in check_uniqueness(
        rows_of(row(), row())
    )] == [3]


def test_u1_clean_rows_have_no_duplicates():
    rows = rows_of(
        row(),
        row(staff_id="S10002", firstname="Сүх",
            email="sukh.b@example.edu")
    )
    assert check_uniqueness(rows) == []


def test_u2_same_id_for_different_people_is_found():
    rows = rows_of(
        row(),
        row(lastname="Дорж", firstname="Сүх")
    )
    assert any("U2" in why for _, why in check_uniqueness(rows))


def test_u2_same_id_for_same_person_is_not_reported():
    rows = rows_of(row(), row(email="bold2@example.edu"))
    assert not any("U2" in why for _, why in check_uniqueness(rows))


# 2. Completeness

def test_completeness_missing_email_is_found():
    found = check_completeness(rows_of(row(email="")))
    assert (2, "C1 email утга дутуу") in found


def test_completeness_clean_row_is_not_reported():
    assert check_completeness(rows_of(row())) == []


# 3. Validity

def test_validity_bad_email_is_found():
    found = check_validity(rows_of(row(email="bad-email")))
    assert any("V2" in why for _, why in found)


def test_validity_future_hire_date_is_found():
    found = check_validity(rows_of(row(hire_date="2027-01-01")))
    assert any("V4" in why for _, why in found)


def test_validity_bad_room_is_found():
    found = check_validity(rows_of(row(room="12")))
    assert any("V6" in why for _, why in found)


def test_validity_clean_row_is_not_reported():
    assert check_validity(rows_of(row())) == []


# 4. Consistency

def test_consistency_latin_name_is_found():
    found = check_consistency(rows_of(row(firstname="Bold")))
    assert any("S2" in why for _, why in found)


def test_consistency_invalid_education_is_found():
    found = check_consistency(rows_of(row(education="Коллеж")))
    assert any("S4" in why for _, why in found)


def test_consistency_clean_row_is_not_reported():
    assert check_consistency(rows_of(row())) == []


# 5. Accuracy

def test_accuracy_unknown_unit_id_is_found():
    found = check_accuracy(
        rows_of(row(unit_id="U99")),
        {"U01": "Компьютерийн ухааны тэнхим"}
    )
    assert any("A1" in why for _, why in found)


def test_accuracy_wrong_unit_name_is_found():
    found = check_accuracy(
        rows_of(row(unit_name="Буруу нэр")),
        {"U01": "Компьютерийн ухааны тэнхим"}
    )
    assert any("A2" in why for _, why in found)


def test_accuracy_clean_unit_is_not_reported():
    found = check_accuracy(
        rows_of(row()),
        {"U01": "Компьютерийн ухааны тэнхим"}
    )
    assert found == []


# 6. Timeliness

def test_timeliness_old_updated_date_is_found():
    found = check_timeliness(rows_of(row(updated_at="2024-08-31")))
    assert any("T1" in why for _, why in found)


def test_timeliness_recent_updated_date_is_not_reported():
    assert check_timeliness(rows_of(row())) == []


# 7. k-anonymity

def test_k_anonymity_finds_unique_group():
    rows = rows_of(
        row(),
        row(staff_id="S10002", lastname="Дорж",
            firstname="Сүх", unit_id="U02",
            unit_name="Математикийн тэнхим")
    )
    assert k_anonymity(rows) == [2, 3]


def test_k_anonymity_does_not_flag_repeated_group():
    rows = rows_of(
        row(),
        row(staff_id="S10002", lastname="Дорж",
            firstname="Сүх", email="dorj@example.edu")
    )
    assert k_anonymity(rows) == []

def test_completeness_placeholder_room_is_found():
    found = check_completeness(rows_of(row(room="мэдээлэл байхгvй")))
    assert any("C2 room" in reason for _, reason in found)


def test_completeness_placeholder_ext_phone_is_found():
    found = check_completeness(rows_of(row(ext_phone="-")))
    assert any("C2 ext_phone" in reason for _, reason in found)


def test_validity_does_not_double_count_placeholder_room():
    found = check_validity(rows_of(row(room="мэдээлэл байхгvй")))
    assert not any("room" in reason for _, reason in found)


def test_validity_email_with_trailing_dot_is_found():
    found = check_validity(rows_of(row(email="nomin.n@example.edu.")))
    assert any("V2" in reason for _, reason in found)


def test_consistency_accepts_oe_and_ue_cyrillic_letters():
    found = check_consistency(
        rows_of(row(lastname="Өлзий", firstname="Үүрцайх"))
    )
    assert not any("S2" in reason for _, reason in found)
