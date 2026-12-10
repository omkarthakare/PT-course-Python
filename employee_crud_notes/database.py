from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URI = "mysql+pymysql://root:Omkar123%40@localhost/employeedb"

# Give your MySQL username, password, and database name.

engine = create_engine(DATABASE_URI)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()