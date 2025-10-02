from sqlmodel import create_engine, SQLModel
import os
from dotenv import load_dotenv

load_dotenv()
USER_DB = os.getenv("USER_DB")
PASSWORD_DB = os.getenv("PASSWORD_DB")
HOST_DB = os.getenv("HOST_DB")
PORT_DB = os.getenv("PORT_DB")
NAME_DB = os.getenv("NAME_DB")
DATABASE_URL = f"mysql+pymysql://{USER_DB}:{PASSWORD_DB}@{HOST_DB}:{PORT_DB}/{NAME_DB}"

def engine_connect():
    engine = create_engine(DATABASE_URL)
    return engine


def init_db():
    """Crea las tablas automáticamente si no existen."""
    SQLModel.metadata.create_all(engine_connect())