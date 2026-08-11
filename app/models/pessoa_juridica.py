
from __future__ import annotations

from sqlalchemy import Float, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from ..database import Base
from .transacao import Transacao

class PessoaJuridica(Base):
    __tablename__ = "pessoa_juridica"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True,
    )

    razao_social: Mapped[str] = mapped_column(
        String(150),
        nullable=False,
    )

    nome_fantasia: Mapped[str] = mapped_column(
        String(150),
        nullable=False,
    )

    cnpj: Mapped[str] = mapped_column(
        String(30),
        unique=True,
        index=True,
        nullable=False,

     )

    faturamneto_mensal: Mapped[float] = mapped_column(
        Float,
        nullable=False,
     )

    celular: Mapped[str] = mapped_column(
        String(30),
        nullable=False,
     )

    email: Mapped[str] = mapped_column(
        String(150),
        unique=True,
        index=True,
        nullable=False,
     )

    categoria: Mapped[str] = mapped_column(
        String(50),
        default="Pessoa Juridica",
        nullable=False,
     )

    saldo: Mapped[float] = mapped_column(
        Float,
        default=0.0,
        nullable=False,
     )


    transacoes: Mapped[list["Transacao"]] = relationship(
        "Transacao",
        back_populates="pessoa_juridica",
    )


