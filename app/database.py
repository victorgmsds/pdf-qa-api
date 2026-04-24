from sqlalchemy import create_engine, Column, Integer, String, Text, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime

# Cria o banco SQLite na raiz do projeto
engine = create_engine("sqlite:///./qa_history.db")
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

# Tabela de histórico de perguntas e respostas
class QAHistory(Base):
    __tablename__ = "qa_history"

    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String, nullable=False)       # nome do PDF enviado
    question = Column(Text, nullable=False)         # pergunta do usuário
    answer = Column(Text, nullable=False)           # resposta do Claude
    created_at = Column(DateTime, default=datetime.now)

# Cria as tabelas no banco (roda na inicialização)
def init_db():
    Base.metadata.create_all(bind=engine)

# Dependência para injetar sessão nas rotas
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()