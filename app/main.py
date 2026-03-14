from fastapi import FastAPI

from app.api.v1.routes_vehicle import router as vehicle_router
from app.api.v1.routes_auth import router as auth_router

# FIRST create app
app = FastAPI()

# THEN include routers
app.include_router(auth_router)
app.include_router(vehicle_router)