from sqlalchemy import select

from app.database.models.users import User
from app.database.models.estates import Estate
from app.database.db_connection import session


def get_estates():
    stmt = select(Estate)
    data = session.execute(stmt)
    session.commit()
    return [row[0] for row in data]

def get_estate_by_id(id):
    stmt = select(Estate).where(Estate.id == id)
    data = session.execute(stmt).scalar()
    session.commit()
    return data

def filter_by_estate(status):
    stmt = select(Estate).where(Estate.status == status)
    data = session.execute(stmt)
    session.commit()
    return [row[0] for row in data]

def add_new_estate(estate):
    new_estate = Estate(**estate)
    session.add(new_estate)
    session.commit()


def modify_estate(updated_estate):
    estate = session.query(Estate).filter_by(id=updated_estate["id"]).first()

    if estate:
        estate.name = updated_estate["name"]
        estate.price = updated_estate["price"]
        estate.status = updated_estate["status"]
        session.commit()
        return True  # Indicate successful update
    else:
        return False
    
    
def delete_estate_by_id (estate_id):
    stmt = select(Estate).where(Estate.id == int(estate_id))
    print(stmt)
    try:
        data = session.execute(stmt)
        print(data)
        session.query(Estate).filter_by(id=estate_id).delete() 
        session.commit()
        return True
    except Exception:
        return False
    

# def add_new_client(client):
#     new_user = Client(**client)
#     session.add(new_user)
#     session.commit()