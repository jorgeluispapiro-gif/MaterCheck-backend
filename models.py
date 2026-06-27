from datetime import datetime
from sqlalchemy import Column, DateTime, ForeignKey, Integer, String, Text
from sqlalchemy.orm import relationship
from database import Base

class Usuario(Base):
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True)
    nome = Column(String(200), nullable=False)
    email = Column(String(200), unique=True, nullable=False)
    data_criacao = Column(DateTime, default=datetime.now)
    checklists = relationship("Checklist", back_populates="usuario", cascade="all, delete-orphan")


class Checklist(Base):
    __tablename__ = "checklists"

    id = Column(Integer, primary_key=True)
    titulo = Column(String(200), nullable=False)
    descricao = Column(Text, nullable=True)
    origem = Column(String(20), nullable=False)
    usuario_id = Column(Integer, ForeignKey("usuarios.id", ondelete="CASCADE"), nullable=True)
    data_criacao = Column(DateTime, default=datetime.now)

    usuario = relationship("Usuario", back_populates="checklists")
    itens = relationship("ItemChecklist", back_populates="checklist", cascade="all, delete-orphan")


class ItemChecklist(Base):
    __tablename__ = "itens_checklist"

    id = Column(Integer, primary_key=True)
    checklist_id = Column(Integer, ForeignKey("checklists.id", ondelete="CASCADE"), nullable=False)
    texto = Column(Text, nullable=False)
    ordem = Column(Integer, nullable=True)
    obrigatorio = Column(Integer, default=1)

    checklist = relationship("Checklist", back_populates="itens")
