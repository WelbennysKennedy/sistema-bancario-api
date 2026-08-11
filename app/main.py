from fastapi import FastAPI

from app.database import Base, engine
from app.models.pessoa_fisica import PessoaFisica
from app.models.pessoa_juridica import PessoaJuridica
from app.models.transacao import Transacao


Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="API de Transações", 
    description="API para gerenciar transações financeiras", 
    version="1.0.0"
)

@app.get("/")
def pagina_inicial():
    return {"mensagem": "Sistema Bancario API funcionando"}


@app.get("/health")
def health():
    return {"status": "online"}

