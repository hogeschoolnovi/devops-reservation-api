from sqlalchemy.orm import Session

from app.models import Room


def test_create_room(client, test_engine):
    response = client.post(
        "/rooms",
        json={"name": "Atlas", "capacity": 12, "location": "Ground floor"},
    )
    assert response.status_code == 201
    data = response.json()
    with Session(test_engine) as session:
        stored = session.get(Room, data["id"])
        assert stored is not None
        assert stored.name == "Atlas"
        assert stored.capacity == 12


def test_list_rooms(client, room):
    response = client.get("/rooms")
    assert response.status_code == 200
    assert response.json() == [room]
