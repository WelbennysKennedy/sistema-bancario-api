from sqlalchemy import inspect
from sqlalchemy.orm import configure_mappers

import app.main
from app.database import engine

def test_tabelas_devemexistir_no_banco():
    inspector = inspect(engine)

    tabelas = inspector.get_table_names()

    assert "pessoa_fisica" in tabelas
    assert "pessoa_juridica" in tabelas
    assert "transacoes" in tabelas


def test_mapeamento_de_transacoes_deve_ser_valido():
    configure_mappers()
