from fastapi import FastAPI

from app.routes.items import router as items_router

app = FastAPI(title="Strug City Items API")
app.include_router(items_router)
