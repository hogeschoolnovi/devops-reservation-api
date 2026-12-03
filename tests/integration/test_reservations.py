from sqlalchemy.orm import Session

from app.models import Reservation


def test_create_reservation(client, reservation_data, test_engine):
    response = client.post("/reservations", json=reservation_data)
    assert response.status_code == 201
    data = response.json()
    with Session(test_engine) as session:
        stored = session.get(Reservation, data["id"])
        assert stored is not None
        assert stored.room_id == reservation_data["room_id"]
        assert stored.title == reservation_data["title"]
    assert client.get(f"/reservations/{data['id']}").json() == data


def test_unknown_room(client, reservation_data):
    reservation_data["room_id"] += 1000
    response = client.post("/reservations", json=reservation_data)
    assert response.status_code == 404


def test_overlapping_reservation(client, reservation_data):
    assert client.post("/reservations", json=reservation_data).status_code == 201
    reservation_data["start_time"] = "2030-01-15T09:30:00Z"
    reservation_data["end_time"] = "2030-01-15T10:30:00Z"
    response = client.post("/reservations", json=reservation_data)
    assert response.status_code == 409


def test_cancel_reservation(client, reservation_data, test_engine):
    created = client.post("/reservations", json=reservation_data)
    assert created.status_code == 201
    reservation_id = created.json()["id"]
    response = client.delete(f"/reservations/{reservation_id}")
    assert response.status_code == 204
    with Session(test_engine) as session:
        assert session.get(Reservation, reservation_id) is None
    assert client.get(f"/reservations/{reservation_id}").status_code == 404
