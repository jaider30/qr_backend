from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
import os
from dotenv import load_dotenv
from backend.qr.routes.user_routes import router as user_router
from backend.qr.routes import auth as auth_routes
from backend.connectdata import create_db_tables, get_session, seed_data

load_dotenv()
frontend_url = os.getenv("FRONTEND_URL")

app = FastAPI(title="QR Backend API")

app.include_router(user_router)
app.include_router(auth_routes.router)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[frontend_url] if frontend_url else ["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
async def on_startup():
    # Crear tablas automáticamente
    create_db_tables()
    seed_data()




