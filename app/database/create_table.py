from app.database.models.base import Base
from app.database.models.estates import Estate

from app.database.db_connection import engine

Base.metadata.create_all(engine)
