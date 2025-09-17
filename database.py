# database.py
from databases import Database
from sqlalchemy import MetaData, create_engine

# SQLite URL (creates test.db in the same folder)
DATABASE_URL = "sqlite:///./test.db"

# Async database connection
database = Database(DATABASE_URL)

# SQLAlchemy metadata for table definitions
metadata = MetaData()

# Optional SQLAlchemy engine (for migrations or sync queries)
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
