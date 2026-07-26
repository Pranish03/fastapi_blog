from fastapi import FastAPI

from database import Base, engine
from models.user import User
from routes.user_routes import router as user_router

Base.metadata.create_all(bind=engine)

app = FastAPI()
app.include_router(user_router)
