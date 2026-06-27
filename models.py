from datetime import datetime
from sqlalchemy import Column, DateTime, Integer, String
from database import Base

class Usuario(Base):
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True)
    nome = Column(String(200), nullable=False)
    email = Column(String(200), unique=True, nullable=False)
    data_criacao = Column(DateTime, default=datetime.now)
