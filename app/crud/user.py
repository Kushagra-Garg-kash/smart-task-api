from sqlalchemy.orm import Session
from app.models.user import User
from app.core.security import hash_password

def get_user_by_email(db: Session, email: str):
    return db.query(User).filter(User.email == email).first()

def create_user(db: Session, email: str, password: str):
    print("TYPE OF PASSWORD:", type(password))
    print("PASSWORD VALUE:", password)
    
    hashed_pw = hash_password(password)
    db_user = User(email = email, hashed_password = hashed_pw)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

