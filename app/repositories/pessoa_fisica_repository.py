from sqlalchemy.orm import Session

from app.models.pessoa_fisica import PessoaFisica
from app.models.transacao import Transacao
from app.schemas.pessoa_fisica_schema import PessoaFisicaCreate

class PessoaFisicaRepository:
    def __init__(self, database: Session):
        self.database = database

    def criar(self, pessoa_fisica_dados: PessoaFisicaCreate) -> PessoaFisica:
        nova_pessoa_fisica = PessoaFisica(
            nome_completo=pessoa_fisica_dados.nome_completo,
            idade=pessoa_fisica_dados.idade,
            renda_mensal=pessoa_fisica_dados.renda_mensal,
            celular=pessoa_fisica_dados.celular,
            email=pessoa_fisica_dados.email,
        )
        self.database.add(nova_pessoa_fisica)
        self.database.commit()
        self.database.refresh(nova_pessoa_fisica)

        return nova_pessoa_fisica

    def listar(self) -> list[PessoaFisica]:
        return self.database.query(PessoaFisica).all()

    def buscar_por_id(self, pessoa_fisica_id: int) -> PessoaFisica | None:
        return (
            self.database
            .query(PessoaFisica)
            .filter(PessoaFisica.id == pessoa_fisica_id)
            .first()
        )

    def atualizar(self, pessoa_fisica: PessoaFisica) -> PessoaFisica:
        self.database.commit()
        self.database.refresh(pessoa_fisica)

        return pessoa_fisica

    def criar_transacao(
        self,
        pessoa_fisica_id: int,
        tipo: str,
        valor: float,
    ) -> Transacao:
        nova_transacao = Transacao(
            tipo=tipo,
            valor=valor,
            pessoa_fisica_id=pessoa_fisica_id,
        )

        self.database.add(nova_transacao)
        self.database.commit()
        self.database.refresh(nova_transacao)

        return nova_transacao

    def listar_extrato(self, pessoa_fisica_id: int) -> list[Transacao]:
        return (
            self.database
            .query(Transacao)
            .filter(Transacao.pessoa_fisica_id == pessoa_fisica_id)
            .all()
        )

