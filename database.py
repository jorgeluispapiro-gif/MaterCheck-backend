from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base


DIRETORIO_BACKEND = Path(__file__).resolve().parent
CAMINHO_BANCO = DIRETORIO_BACKEND / "matercheck.db"
URL_BANCO = f"sqlite:///{CAMINHO_BANCO}"


motor = create_engine(URL_BANCO, connect_args={"check_same_thread": False})

SessaoBanco = sessionmaker(autocommit=False, autoflush=False, bind=motor)
Base = declarative_base()

