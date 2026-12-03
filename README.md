# Room Reservation API

A REST API for managing meeting rooms and their reservations.

## Local development

Requirements: Python 3.12 and PostgreSQL 16.

Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

On Windows PowerShell, activate with `.venv\Scripts\Activate.ps1`.

Using a local PostgreSQL administrator account, run the following SQL commands once, in autocommit mode:

```sql
CREATE ROLE reservation_dev LOGIN PASSWORD 'local-dev-password';
CREATE DATABASE reservations OWNER reservation_dev;
CREATE DATABASE reservations_test OWNER reservation_dev;
```

Use these credentials only on your local development database.

From the project directory, apply the initial migration and start the API:

```bash
alembic upgrade head
python run.py
```

Interactive API documentation: http://127.0.0.1:8000/docs

## Tests

Run from the project directory:

```bash
python -m pytest tests/unit
python -m pytest tests/integration
```

Integration tests use the separate local `reservations_test` database and recreate its application tables. Do not store valuable data in that database.

## API

| Method | Path | Description |
| --- | --- | --- |
| GET | /rooms | List rooms |
| GET | /rooms/{id} | Get a room |
| POST | /rooms | Create a room |
| PATCH | /rooms/{id} | Update a room |
| GET | /reservations | List reservations |
| GET | /reservations/{id} | Get a reservation |
| POST | /reservations | Create a reservation |
| DELETE | /reservations/{id} | Cancel a reservation |

Example room:

```json
{
  "name": "Orion",
  "capacity": 8,
  "location": "First floor"
}
```

Example reservation (replace the room ID with the ID of an existing room):

```json
{
  "room_id": 1,
  "title": "Project meeting",
  "start_time": "2030-01-15T09:00:00Z",
  "end_time": "2030-01-15T10:00:00Z",
  "attendees": 4
}
```

Reservation times must include a timezone. Reservations must have a positive duration, fit the room capacity, and not overlap another reservation for the same room. Inactive rooms cannot be reserved.

Use fictional room names and reservation titles.
