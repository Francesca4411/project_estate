from app.database.models.base import Base
from sqlalchemy import Column, Integer, String, DECIMAL


class Estate(Base):
    id: int
    name: str
    status: str
    city: str
    m2: int
    price: DECIMAL
    type: str
    description: str

    __tablename__ = "estates"

    id = Column("id", Integer, primary_key=True, autoincrement=True)
    name = Column("name", String, nullable=False)
    status = Column("status", String, nullable=False)
    city = Column("city", String, nullable=False)
    m2 = Column("m2", Integer, nullable=False)
    price = Column("price", DECIMAL, nullable=False)
    type = Column("type", String, nullable=False)
    description = Column("description", String, nullable=False)
