# ============================================================================
# � Sistema de Gerenciamento de Clientes
# Backend: FastAPI + SQLAlchemy + Pydantic
# ============================================================================
# Descrição: API RESTful para gerenciar e filtrar clientes por categoria
# Executar: uvicorn app:app --reload
# ============================================================================

from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import create_engine, Column, String, DateTime, Boolean, func
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from pydantic import BaseModel, field_validator
from datetime import datetime
import uuid
import re

# ============================================================================
# 1. CONFIGURAÇÃO DO BANCO DE DADOS (SQLite)
# ============================================================================
DATABASE_URL = "sqlite:///./clientes.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


# ============================================================================
# 2. MODELO DE BANCO DE DADOS - Cliente
# ============================================================================
class Cliente(Base):
    __tablename__ = "clientes"

    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    codigo = Column(String, unique=True, index=True)
    nome = Column(String, index=True)
    categoria = Column(String, index=True)
    email = Column(String, index=True)
    telefone = Column(String)
    endereco = Column(String)
    ativo = Column(Boolean, default=True, index=True)
    data_cadastro = Column(DateTime, index=True, default=datetime.utcnow)


Base.metadata.create_all(bind=engine)


# ============================================================================
# 3. MODELOS PYDANTIC - Validação de Dados
# ============================================================================

class ClienteCreate(BaseModel):
    codigo: str
    nome: str
    categoria: str
    email: str
    telefone: str = ""
    endereco: str = ""
    
    @field_validator('codigo')
    @classmethod
    def validate_codigo(cls, v):
        if not re.match(r'^[a-zA-Z0-9_-]+$', v):
            raise ValueError('Código contém caracteres inválidos')
        if len(v) < 3 or len(v) > 20:
            raise ValueError('Código deve ter entre 3 e 20 caracteres')
        return v.upper()
    
    @field_validator('nome')
    @classmethod
    def validate_nome(cls, v):
        if len(v) < 3 or len(v) > 100:
            raise ValueError('Nome deve ter entre 3 e 100 caracteres')
        return v
    
    @field_validator('categoria')
    @classmethod
    def validate_categoria(cls, v):
        categorias_validas = ['Restaurante', 'Academia', 'Loja', 'Clínica', 'Consultório', 
                             'Hotel', 'Escola', 'Escritório', 'Salão', 'Oficina', 'Outro']
        if v not in categorias_validas:
            raise ValueError(f'Categoria inválida')
        return v
    
    @field_validator('email')
    @classmethod
    def validate_email(cls, v):
        if not re.match(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', v):
            raise ValueError('Email inválido')
        return v
    
    @field_validator('telefone')
    @classmethod
    def validate_telefone(cls, v):
        if v and not re.match(r'^\d{10,15}$', v.replace('-', '').replace(' ', '')):
            raise ValueError('Telefone inválido')
        return v


class ClienteUpdate(BaseModel):
    nome: str = None
    categoria: str = None
    email: str = None
    telefone: str = None
    endereco: str = None
    ativo: bool = None


class ClienteResponse(BaseModel):
    id: str
    codigo: str
    nome: str
    categoria: str
    email: str
    telefone: str
    endereco: str
    ativo: bool
    data_cadastro: datetime
    
    class Config:
        from_attributes = True


# ============================================================================
# 4. INICIALIZAÇÃO DO FASTAPI
# ============================================================================
app = FastAPI(
    title="Sistema de Gerenciamento de Clientes",
    description="API RESTful para gerenciar clientes",
    version="1.0.0"
)

# ============================================================================
# 5. CONFIGURAÇÃO DE CORS
# ============================================================================
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE"],
    allow_headers=["*"],
)


# ============================================================================
# 6. DEPENDÊNCIA - Sessão de Banco de Dados
# ============================================================================
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ============================================================================
# 7. ENDPOINTS
# ============================================================================

@app.get("/", tags=["Health"])
async def root():
    return {
        "status": "online",
        "message": "Sistema de Gerenciamento de Clientes",
        "version": "1.0.0"
    }


@app.get("/api/v1/health", tags=["Health"])
async def health_check():
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat()
    }


@app.post("/api/v1/clientes", tags=["Clientes"], response_model=ClienteResponse)
async def criar_cliente(cliente_data: ClienteCreate, db: Session = Depends(get_db)):
    cliente_existente = db.query(Cliente).filter(Cliente.codigo == cliente_data.codigo).first()
    if cliente_existente:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Código '{cliente_data.codigo}' já está cadastrado"
        )
    
    novo_cliente = Cliente(
        id=str(uuid.uuid4()),
        codigo=cliente_data.codigo,
        nome=cliente_data.nome,
        categoria=cliente_data.categoria,
        email=cliente_data.email,
        telefone=cliente_data.telefone,
        endereco=cliente_data.endereco,
        ativo=True,
        data_cadastro=datetime.utcnow()
    )
    
    db.add(novo_cliente)
    db.commit()
    db.refresh(novo_cliente)
    
    return novo_cliente


@app.get("/api/v1/clientes", tags=["Clientes"])
async def listar_clientes(
    db: Session = Depends(get_db),
    categoria: str = None,
    busca: str = None,
    ativo: bool = True
):
    query = db.query(Cliente)
    
    if ativo is not None:
        query = query.filter(Cliente.ativo == ativo)
    
    if categoria:
        query = query.filter(Cliente.categoria == categoria)
    
    if busca:
        query = query.filter(
            (Cliente.nome.ilike(f"%{busca}%")) | 
            (Cliente.codigo.ilike(f"%{busca}%"))
        )
    
    clientes = query.order_by(Cliente.data_cadastro.desc()).all()
    
    return {
        "status": "success",
        "total": len(clientes),
        "data": clientes
    }


@app.get("/api/v1/clientes/{cliente_id}", tags=["Clientes"], response_model=ClienteResponse)
async def obter_cliente(cliente_id: str, db: Session = Depends(get_db)):
    cliente = db.query(Cliente).filter(Cliente.id == cliente_id).first()
    
    if not cliente:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Cliente não encontrado"
        )
    
    return cliente


@app.get("/api/v1/clientes/codigo/{codigo}", tags=["Clientes"], response_model=ClienteResponse)
async def obter_cliente_por_codigo(codigo: str, db: Session = Depends(get_db)):
    cliente = db.query(Cliente).filter(Cliente.codigo == codigo.upper()).first()
    
    if not cliente:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Cliente com código '{codigo}' não encontrado"
        )
    
    return cliente


@app.put("/api/v1/clientes/{cliente_id}", tags=["Clientes"], response_model=ClienteResponse)
async def atualizar_cliente(
    cliente_id: str,
    cliente_data: ClienteUpdate,
    db: Session = Depends(get_db)
):
    cliente = db.query(Cliente).filter(Cliente.id == cliente_id).first()
    
    if not cliente:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Cliente não encontrado"
        )
    
    update_data = cliente_data.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(cliente, field, value)
    
    db.add(cliente)
    db.commit()
    db.refresh(cliente)
    
    return cliente


@app.delete("/api/v1/clientes/{cliente_id}", tags=["Clientes"])
async def deletar_cliente(cliente_id: str, db: Session = Depends(get_db)):
    cliente = db.query(Cliente).filter(Cliente.id == cliente_id).first()
    
    if not cliente:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Cliente não encontrado"
        )
    
    cliente.ativo = False
    db.add(cliente)
    db.commit()
    
    return {
        "status": "success",
        "message": f"Cliente '{cliente.nome}' marcado como inativo"
    }


@app.get("/api/v1/categorias", tags=["Configurações"])
async def obter_categorias():
    categorias = ['Restaurante', 'Academia', 'Loja', 'Clínica', 'Consultório', 
                 'Hotel', 'Escola', 'Escritório', 'Salão', 'Oficina', 'Outro']
    
    return {
        "status": "success",
        "data": categorias
    }


@app.get("/api/v1/clientes-por-categoria", tags=["Relatórios"])
async def clientes_por_categoria(db: Session = Depends(get_db)):
    """Retorna estatísticas de clientes por categoria"""
    
    resultado = db.query(
        Cliente.categoria,
        func.count(Cliente.id).label("total")
    ).filter(Cliente.ativo == True).group_by(Cliente.categoria).all()
    
    dados = {item[0]: item[1] for item in resultado}
    
    return {
        "status": "success",
        "data": dados
    }
