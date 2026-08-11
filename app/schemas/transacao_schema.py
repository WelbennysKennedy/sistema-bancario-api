from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class ValorTransacao(BaseModel):
    valor: float = Field(
        gt=0,
    )


class TransacaoResponse(BaseModel):
    id: int
    tipo: str
    valor: float
    data: datetime
    pessoa_fisica_id: int | None = None
    pessoa_juridica_id: int | None = None

    model_config = ConfigDict(from_attributes=True)