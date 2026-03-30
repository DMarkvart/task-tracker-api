from fastapi import FastAPI
from routes.health import router as health_router
from routes.tasks import router as task_router
from storage.db import init_db

app = FastAPI(title="Task tracker")

app.include_router(health_router)
app.include_router(task_router)
init_db()
