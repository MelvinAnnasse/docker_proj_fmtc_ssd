
from sqlalchemy import create_engine, inspect
import os

DATABASE_URL = os.getenv("DATABASE_URL")

def test_tables_created():
    engine = create_engine(DATABASE_URL)
    inspector = inspect(engine)

    tables = inspector.get_table_names()

    assert len(tables) > 0
