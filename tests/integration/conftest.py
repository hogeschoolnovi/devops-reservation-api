import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.database import Base, get_db
from app.main import app

TEST_DATABASE_URL = "postgresql+psycopg://reservation_dev:local-dev-password@localhost:5432/reservations_test"


@pytest.fixture
def test_engine():
    engine = create_engine(TEST_DATABASE_URL)
    if engine.url.database != "reservations_test":
        raise RuntimeError("Integration tests require the reservations_test database")
    try:
        Base.metadata.drop_all(engine)
        Base.metadata.create_all(engine)
        yield engine
    finally:
        try:
            Base.metadata.drop_all(engine)
        finally:
            engine.dispose()


@pytest.fixture
def client(test_engine):
    sessions = sessionmaker(bind=test_engine, expire_on_commit=False)

    def override_get_db():
        with sessions() as session:
            yield session

    app.dependency_overrides[get_db] = override_get_db
    try:
        with TestClient(app) as test_client:
            yield test_client
    finally:
        app.dependency_overrides.clear()


@pytest.fixture
def room(client):
    response = client.post(
        "/rooms",
        json={"name": "Orion", "capacity": 8, "location": "First floor"},
    )
    assert response.status_code == 201
    return response.json()


@pytest.fixture
def reservation_data(room):
    return {
        "room_id": room["id"],
        "title": "Project meeting",
        "start_time": "2030-01-15T09:00:00Z",
        "end_time": "2030-01-15T10:00:00Z",
        "attendees": 4,
    }
