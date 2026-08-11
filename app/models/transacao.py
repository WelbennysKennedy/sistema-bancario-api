
from datetime import datetime, timezone

from sqlalchemy import DateTime, Float, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class Transacao(Base):
    __tablename__ = "transacoes"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True,
    )

    tipo: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
    )

    valor: Mapped[float] = mapped_column(
        Float,
        nullable=False,
    )

    data: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )

    pessoa_fisica_id: Mapped[int | None] = mapped_column(
        ForeignKey("pessoa_fisica.id"),
        nullable=True,
    )

    pessoa_juridica_id: Mapped[int | None] = mapped_column(
        ForeignKey("pessoa_juridica.id"),
        nullable=True,
    )

    pessoa_fisica: Mapped["PessoaFisica | None"] = relationship(
        "PessoaFisica",
        back_populates="transacoes",
    )

    pessoa_juridica: Mapped["PessoaJuridica | None"] = relationship(
        "PessoaJuridica",
        back_populates="transacoes",
    )
