from sqlalchemy import create_engine, Column, String, Integer, Boolean, ForeignKey, DateTime, event
from sqlalchemy.orm import declarative_base


db = create_engine("sqlite:///encomendas.db")
Base = declarative_base() # Diz a classe que ela vai ser uma tabela da base de dados

class Cliente(Base):
    __tablename__ = "clientes"
    id = Column("id",Integer,primary_key=True,autoincrement=True)
    nome = Column("nome",String,nullable=False) # Preenchimento obrigatório
    email = Column("email",String,nullable=False)
    telemovel = Column("telemovel",Boolean,default=True)

    def __init__(self,nome,email,telemovel):
        self.nome = nome
        self.email = email
        self.email = email
        self.telemovel = telemovel

    def __str__(self):
        return f"{self.nome} ({self.email}) - Contacto: {self.telemovel}"

class Produto(Base):
    __tablename__ = "produtos"
    id = Column("id",Integer,primary_key=True,autoincrement=True)
    nome = Column("nome",String,nullable=False) # Preenchimento obrigatório
    descricao = Column("descricao",String,nullable=False)
    preco = Column("preco,",float,nullable=False)
    stock = Column("stock,",Integer,default=0)

    def __init__(self,nome,descricao,preco,stock=100):
        self.nome = nome
        self.descricao = descricao
        self.preco = preco
        self.stock = stock

    def __str__(self):
        return f"{self.nome} (Stock: {self.stock} Unidades)"

class Encomenda(Base):
    __tablename__ = "produtos"
    id = Column("id",Integer,primary_key=True,autoincrement=True)
    data = Column("data",DateTime)
    cliente_id = Column("cliente_id",ForeignKey("clientes.id"))
    estado = Column("estado,",String(15),default="pendente")

    def __init__(self,data,cliente_id,estado="pendente"):
        self.data = data
        self.cliente_id = cliente_id
        self.estado = estado

    def __str__(self):
        return f"Encomenda do cliente no. {self.cliente_id} encontra-se no estado {self.estado}"

class LinhaEncomenda(Base):
    # id, quantidade, preco_unitario, encomenda_id, produto_id
    __tablename__ = "linhaEncomenda"
    id = Column("id",Integer,primary_key=True,autoincrement=True)
    quantidade = Column("quantidade",Integer)
    preco_unitario = Column("preco_unitario",float,nullable=False)
    encomenda_id = Column("encomenda_id,",ForeignKey("encomendas.id"))
    produto_id = Column("estado,",ForeignKey("produtos.id"))

    def __init__(self,quantidade,preco_unitario,encomenda_id,produto_id):
        self.quantidade = quantidade
        self.preco_unitario = preco_unitario
        self.encomenda_id = encomenda_id
        self.produto_id = produto_id

    def __str__(self):
        return f"Encomenda no. {self.encomenda_id} - Produto no. {self.produto_id} ( {self.quantidade} Unidades )"