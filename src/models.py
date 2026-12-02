import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import (
    Boolean,
    Column,
    Float,
    ForeignKey,
    Integer,
    String,
    create_engine,
)
from sqlalchemy.orm import declarative_base, relationship

BASE_DIR = Path(__file__).resolve().parent.parent

env_file = BASE_DIR / ".env"

load_dotenv(env_file)


DATABASE_URL = os.getenv("DATABASE_URL")

# Criação de conexão com o banco de dados
db = create_engine(DATABASE_URL, pool_pre_ping=True)

# Criação da base do banco de dados
Base = declarative_base()

# criação das classes/tabelas no banco de dados


# usuarios
class usuario(Base):
    __tablename__ = "usuarios"

    id = Column("id", Integer, primary_key=True, autoincrement=True)
    nome = Column("nome", String)
    email = Column("email", String, nullable=False)
    senha = Column("senha", String)
    ativo = Column("ativo", Boolean)
    admin = Column("admin", Boolean, default=False)

    def __init__(self, nome, email, senha, ativo=True, admin=False):
        self.nome = nome
        self.email = email
        self.senha = senha
        self.ativo = ativo
        self.admin = admin


# pedido
class pedido(Base):
    __tablename__ = "Pedidos"

    """STATUS_PEDIDOS = {("PENDENTE","PENDENTE"),
                      ("CANCELADO", "CANCELADO"),
                      ("FINALIZADO", "FINALIZADO"),
                      ("EM PREPARO", "EM PREPARO")}"""

    id = Column("id", Integer, primary_key=True, autoincrement=True)
    status = Column("status", String)
    usuario = Column("usuario", ForeignKey("usuarios.id"))
    preco = Column("preco", Float, nullable=False)
    itens = relationship("itenspedido", cascade="all, delete")

    def __init__(self, usuario=str, status="Pendente", preco=0):
        self.usuario = usuario
        self.preco = preco
        self.status = status

    def calcular_preco(self):
        preco_pedido = 0
        for item in self.itens:
            preco_item = item.preco_unitario * item.quantidade
            preco_pedido += preco_item

        self.preco = preco_pedido


# itenspedidos
class itenspedido(Base):
    __tablename__ = "Itens"

    """TAMANHOS = {("PEQUENO", "PEQUENO"),
                ("BROTO","BROTO"),
                ("MEDIO","MEDIO"),
                ("GRANDE","GRANDE"),
                ("FAMILIA","FAMILIA"),
                ("GRANDE-FAMILIA","GRANDE-FAMILIA")}"""

    id = Column("id", Integer, primary_key=True, autoincrement=True)
    quantidade = Column("quantidade", Integer, nullable=False)
    sabor = Column("sabor", String)
    tamanho = Column("tamanho", String, nullable=False)
    preco_unitario = Column("Preco_unitario", Float, nullable=False)
    pedidos = Column("pedidos", ForeignKey("Pedidos.id"))

    def __init__(self, quantidade, sabor, tamanho, preco_unitario, pedidos):
        self.quantidade = quantidade
        self.sabor = sabor
        self.tamanho = tamanho
        self.preco_unitario = preco_unitario
        self.pedidos = pedidos


# Executa a criação dos metadados do seu banco (cria o banco de dados)
print(DATABASE_URL)
