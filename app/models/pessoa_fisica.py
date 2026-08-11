from __future__ import annotations

from sqlalchemy import Float, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from ..database import Base
from .transacao import Transacao

class PessoaFisica(Base):
    __tablename__ = "pessoa_fisica"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True,
    )

    nome_completo: Mapped[str] = mapped_column(
        String(150),
        nullable=False,

     )

    idade: Mapped[int] = mapped_column(
        Integer,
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
        default="Pessoa Fisica",
        nullable=False,
    )

    saldo: Mapped[float] = mapped_column(
        Float,
        default=0.0,
        nullable=False,
    )

    transacoes: Mapped[list["Transacao"]] = relationship(
        "Transacao",
        back_populates="pessoa_fisica",
        
    )






