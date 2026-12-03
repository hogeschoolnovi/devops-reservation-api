from datetime import datetime


def validate_reservation(
    start_time: datetime,
    end_time: datetime,
    attendees: int,
    capacity: int,
    is_active: bool,
) -> None:
    if end_time <= start_time:
        raise ValueError("End time must be after start time")
    if attendees < 1:
        raise ValueError("At least one attendee is required")
    if attendees > capacity:
        raise ValueError("Room capacity exceeded")
    if not is_active:
        raise ValueError("Room is inactive")


def periods_overlap(
    start: datetime, end: datetime, other_start: datetime, other_end: datetime
) -> bool:
    return start < other_end and other_start < end
