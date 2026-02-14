from fastapi import FastAPI
from app.routers import locations

app = FastAPI(title="TrafficSSB API")

app.include_router(locations.router)
