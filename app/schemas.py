from datetime import datetime

from pydantic import AwareDatetime, BaseModel, ConfigDict, Field


class RoomCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    capacity: int = Field(gt=0)
    location: str = Field(min_length=1, max_length=100)
    is_active: bool = True


class RoomUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=100)
    capacity: int | None = Field(default=None, gt=0)
    location: str | None = Field(default=None, min_length=1, max_length=100)
    is_active: bool | None = None


class RoomRead(RoomCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int


class ReservationCreate(BaseModel):
    room_id: int = Field(gt=0)
    title: str = Field(min_length=1, max_length=150)
    start_time: AwareDatetime
    end_time: AwareDatetime
    attendees: int = Field(gt=0)


class ReservationRead(ReservationCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime
