from fastapi import FastAPI
from routers import student
from config.settings import settings

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    debug=settings.DEBUG
)

app.include_router(
    student.router,
    prefix="/api",
    tags=["Students"]
)