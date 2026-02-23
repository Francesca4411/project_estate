from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, scoped_session


database = "postgresql"
database_dialect = "psycopg2"
username = "username"
password = "my_password"
host_or_ip = "localhost"
port = 5432
database_name = "project_2"
SQLALCHEMY_URL = f"{database}+{database_dialect}://{username}:{password}@{host_or_ip}:{port}/{database_name}"

engine = create_engine(SQLALCHEMY_URL)
session = scoped_session(sessionmaker(bind=engine, autocommit=False, autoflush=False))