from pydantic import BaseModel, ConfigDict, EmailStr, Field


class PessoaFisicaBase(BaseModel):
    nome_completo: str = Field(
        min_length=3,
        max_length=150,
    )

    idade: int = Field(
        ge=0,
        le=120,
    )

    renda_mensal: float = Field(
        ge=0,
    )

    celular: str = Field(
        min_length=8,
        max_length=30,
    )
    email: EmailStr

class PessoaFisicaCreate(PessoaFisicaBase):
    pass

class PessoasFisicaResponse(PessoaFisicaBase):
    id: int
    categoria: str
    saldo: float


    model_config = ConfigDict(from_attributes=True)