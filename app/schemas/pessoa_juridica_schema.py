from pydantic import BaseModel, ConfigDict, EmailStr, Field


class PessoaJuridicaBase(BaseModel):
    razao_social: str = Field(
        min_length=3,
        max_length=150,
    )
    nome_fantasia: str = Field(
        min_length=3,
        max_length=150,
    )
    cnpj: str = Field(
        min_length=8,
        max_length=30,
    )
    faturamento_mensal: float = Field(
        ge=0,
    )
    celular: str = Field(
        min_length=8,
        max_length=30,
    )
    email: EmailStr


class PessoaJuridicaCreate(PessoaJuridicaBase):
    pass


class PessoaJuridicaResponse(PessoaJuridicaBase):
    id: int
    categoria: str
    saldo: float

    model_config = ConfigDict(from_attributes=True)