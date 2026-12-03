import json

from fastapi import APIRouter, Depends, HTTPException, Response
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Reservation, Room
from app.schemas import ReservationCreate, ReservationRead
from app.services.reservation_service import periods_overlap, validate_reservation

router = APIRouter(prefix="/reservations", tags=["reservations"])


@router.get("", response_model=list[ReservationRead])
def list_reservations(db: Session = Depends(get_db)):
    return db.scalars(select(Reservation).order_by(Reservation.id)).all()


@router.get("/{reservation_id}", response_model=ReservationRead)
def get_reservation(reservation_id: int, db: Session = Depends(get_db)):
    reservation = db.get(Reservation, reservation_id)
    if reservation is None:
        raise HTTPException(404, "Reservation not found")
    return reservation


@router.post("", response_model=ReservationRead, status_code=201)
def create_reservation(data: ReservationCreate, db: Session = Depends(get_db)):
    room = db.scalar(select(Room).where(Room.id == data.room_id).with_for_update())
    if room is None:
        raise HTTPException(404, "Room not found")
    try:
        validate_reservation(
            data.start_time, data.end_time, data.attendees, room.capacity, room.is_active
        )
    except ValueError as exc:
        print("Reservation rejected")
        raise HTTPException(422, str(exc)) from exc

    existing = db.scalars(
        select(Reservation).where(Reservation.room_id == room.id)
    ).all()
    if any(
        periods_overlap(data.start_time, data.end_time, r.start_time, r.end_time)
        for r in existing
    ):
        print("Reservation conflict")
        raise HTTPException(409, "Room already reserved for this period")

    reservation = Reservation(**data.model_dump())
    db.add(reservation)
    db.commit()
    db.refresh(reservation)
    print(f"Reservation created: {reservation.id}")
    return reservation


@router.delete("/{reservation_id}", status_code=204)
def delete_reservation(reservation_id: int, db: Session = Depends(get_db)):
    reservation = db.get(Reservation, reservation_id)
    if reservation is None:
        raise HTTPException(404, "Reservation not found")
    db.delete(reservation)
    db.commit()
    return Response(status_code=204)
