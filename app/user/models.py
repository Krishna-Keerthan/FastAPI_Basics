from sqlalchemy import Column , Integer, Boolean, DateTime, String
from app.utils.db import Base

class UserModel(Base):
    __tablename__ = "UserTable"

    id = Column(Integer, primary_key=True)
    name = Column(String)
    username = Column(String , nullable=False, unique=True)
    hash_password = Column(String, nullable=False)
    email = Column(String, nullable=False, unique=True)