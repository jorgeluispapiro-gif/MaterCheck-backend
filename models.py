from datetime import datetime
from sqlalchemy import Column, DateTime, ForeignKey, Integer, String, Text, UniqueConstraint
from sqlalchemy.orm import relationship
from database import Base

class Usuario(Base):
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True)
    nome = Column(String(200), nullable=False)
    email = Column(String(200), unique=True, nullable=False)
    data_criacao = Column(DateTime, default=datetime.now)
    checklists = relationship("Checklist", back_populates="usuario", cascade="all, delete-orphan")
    execucoes = relationship("Execucao", back_populates="usuario", cascade="all, delete-orphan")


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
    execucoes = relationship("Execucao", back_populates="checklist", cascade="all, delete-orphan")


class ItemChecklist(Base):
    __tablename__ = "itens_checklist"

    id = Column(Integer, primary_key=True)
    checklist_id = Column(Integer, ForeignKey("checklists.id", ondelete="CASCADE"), nullable=False)
    texto = Column(Text, nullable=False)
    ordem = Column(Integer, nullable=True)
    obrigatorio = Column(Integer, default=1)

    checklist = relationship("Checklist", back_populates="itens")
    respostas = relationship("RespostaItem", back_populates="item", cascade="all, delete-orphan")


class Execucao(Base):
    __tablename__ = "execucoes"

    id = Column(Integer, primary_key=True)
    usuario_id = Column(Integer, ForeignKey("usuarios.id", ondelete="CASCADE"), nullable=False)
    checklist_id = Column(Integer, ForeignKey("checklists.id", ondelete="CASCADE"), nullable=False)
    data_inicio = Column(DateTime, default=datetime.now)
    data_ultima_atualizacao = Column(DateTime, default=datetime.now)

    usuario = relationship("Usuario", back_populates="execucoes")
    checklist = relationship("Checklist", back_populates="execucoes")
    respostas = relationship("RespostaItem", back_populates="execucao", cascade="all, delete-orphan")


class RespostaItem(Base):
    __tablename__ = "respostas_itens"
    __table_args__ = (
        UniqueConstraint("execucao_id", "item_id", name="resposta_unica_por_item_execucao"),
    )

    id = Column(Integer, primary_key=True)
    execucao_id = Column(Integer, ForeignKey("execucoes.id", ondelete="CASCADE"), nullable=False)
    item_id = Column(Integer, ForeignKey("itens_checklist.id", ondelete="CASCADE"), nullable=False)
    status = Column(String(30), nullable=False)
    comentario = Column(Text, nullable=True)
    data_resposta = Column(DateTime, default=datetime.now)

    execucao = relationship("Execucao", back_populates="respostas")
    item = relationship("ItemChecklist", back_populates="respostas")


class MensagemApoio(Base):
    __tablename__ = "mensagens_apoio"

    id = Column(Integer, primary_key=True)
    contexto = Column(String(50), nullable=False)
    texto = Column(Text, nullable=False)
    ativo = Column(Integer, default=1)
