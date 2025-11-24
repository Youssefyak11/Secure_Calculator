from fastapi import FastAPI

from .database import Base, engine
from .routers import users, calculations

app = FastAPI(title="Secure Calculator API")


@app.on_event("startup")
def on_startup():
    # Create tables when the app starts (after startup)
    Base.metadata.create_all(bind=engine)


app.include_router(users.router)
app.include_router(calculations.router)
