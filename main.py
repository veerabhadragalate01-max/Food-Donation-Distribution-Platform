from fastapi import FastAPI
from SRC.routes.tasks import router as task_router
from SRC.routes.auth import router as auth_router
from SRC.routes.config.db import db

app = FastAPI (title="Todo APP")

app.include_router(task_router)
app.include_router(auth_router)