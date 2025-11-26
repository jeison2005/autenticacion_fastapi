from fastapi import FastAPI
from routers.userRoutes import router as user_router
from config.database import init_db
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Código que se ejecuta al iniciar la app
    await init_db()
    yield
    # Aquí podrías poner código para shutdown si lo necesitas

app = FastAPI(title="Auth API", lifespan=lifespan)

app.include_router(user_router)
