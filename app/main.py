from fastapi import FastAPI

from app.routers import reservations, rooms

app = FastAPI(title="Room Reservation API")
app.include_router(rooms.router)
app.include_router(reservations.router)


@app.get("/")
def index():
    return {"message": "Room Reservation API"}
