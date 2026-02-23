from app.database.models.base import Base
from sqlalchemy import Column, Integer, String, Table, MetaData


class User(Base):
    id: int
    first_name: str
    last_name: str
    email: str
    status: str
    password1: str
    __tablename__ = "users"

    id = Column("id", Integer, primary_key=True, autoincrement=True)
    first_name = Column("first_name", String, nullable=False)
    last_name = Column("last_name", String, nullable=False)
    email = Column("email", String, nullable=False)
    status = Column("status", String, nullable=False)
    password1 = Column("password1", String, nullable=False)
