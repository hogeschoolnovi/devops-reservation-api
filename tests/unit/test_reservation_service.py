from datetime import datetime, timedelta, timezone

import pytest

from app.services.reservation_service import periods_overlap, validate_reservation

START = datetime(2030, 1, 15, 9, tzinfo=timezone.utc)
END = START + timedelta(hours=1)


def test_valid_reservation():
    validate_reservation(START, END, 4, 8, True)


def test_end_before_start():
    with pytest.raises(ValueError, match="End time"):
        validate_reservation(END, START, 4, 8, True)


def test_equal_start_and_end():
    with pytest.raises(ValueError, match="End time"):
        validate_reservation(START, START, 4, 8, True)


def test_capacity_exceeded():
    with pytest.raises(ValueError, match="capacity"):
        validate_reservation(START, END, 9, 8, True)


def test_inactive_room():
    with pytest.raises(ValueError, match="inactive"):
        validate_reservation(START, END, 4, 8, False)


def test_overlapping_periods():
    assert periods_overlap(START, END, START + timedelta(minutes=30), END + timedelta(hours=1))


def test_adjacent_periods():
    assert not periods_overlap(START, END, END, END + timedelta(hours=1))
