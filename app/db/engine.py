from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base
import os

# DATABASE_URL = "postgresql://postgres:postgres123@localhost:5432/fmtc_ssb_db"
DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(DATABASE_URL)
Base = declarative_base()
