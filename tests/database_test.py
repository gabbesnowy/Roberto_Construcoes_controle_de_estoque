# Executar com: pytest tests/database_test.py -v

from pathlib import Path

import pytest
from alembic.autogenerate import compare_metadata
from alembic.config import Config
from alembic.migration import MigrationContext
from alembic.script import ScriptDirectory
from sqlalchemy import inspect, text
from sqlalchemy.exc import IntegrityError, OperationalError

import app.backend.models  # noqa: F401  (registra os models no metadata)
from app.backend.database import Base, engine

ALEMBIC_INI = Path(__file__).resolve().parents[1] / "alembic.ini"


@pytest.fixture
def conn():
    try:
        connection = engine.connect()
    except OperationalError as exc:
        pytest.skip(f"PostgreSQL de desenvolvimento indisponível: {exc}")
    try:
        yield connection
    finally:
        connection.close()


def test_conectividade(conn):
    assert conn.execute(text("SELECT 1")).scalar_one() == 1


def test_migracao_head_aplicada(conn):
    script = ScriptDirectory.from_config(Config(str(ALEMBIC_INI)))
    head = script.get_current_head()
    atual = MigrationContext.configure(conn).get_current_revision()
    assert atual == head, f"Banco na revisão {atual}, esperado {head}"


def test_tabelas_e_estrutura(conn):
    insp = inspect(conn)
    tabelas = set(insp.get_table_names())
    assert {"administradores", "categorias", "produtos"} <= tabelas
    assert "alembic_version" in tabelas

    colunas = {c["name"] for c in insp.get_columns("produtos")}
    assert {
        "produto_id",
        "categoria_id",
        "produto_nome",
        "produto_descricao",
        "quantidade",
        "criado_em",
    } <= colunas

    pk = insp.get_pk_constraint("produtos")
    assert pk["constrained_columns"] == ["produto_id"]

    assert any(
        fk["referred_table"] == "categorias"
        and fk["constrained_columns"] == ["categoria_id"]
        and fk["options"].get("ondelete") == "RESTRICT"
        and fk["options"].get("onupdate") == "CASCADE"
        for fk in insp.get_foreign_keys("produtos")
    )
    assert any(
        c["name"] == "chk_quantidade_nao_negativa"
        for c in insp.get_check_constraints("produtos")
    )
    assert any(
        u["column_names"] == ["produto_nome"]
        for u in insp.get_unique_constraints("produtos")
    )


def test_crud_e_regras_de_integridade(conn):
    trans = conn.begin()
    try:
        categoria_id = conn.execute(
            text("""
                INSERT INTO categorias (categoria_nome)
                VALUES ('Categoria teste') RETURNING categoria_id
            """)
        ).scalar_one()

        produto_id, criado_em = conn.execute(
            text("""
                INSERT INTO produtos
                    (categoria_id, produto_nome, produto_descricao, quantidade)
                VALUES (:cat, 'Produto teste', 'descricao', 10)
                RETURNING produto_id, criado_em
            """),
            {"cat": categoria_id},
        ).one()
        assert produto_id is not None
        assert criado_em is not None  # server_default now()

        # SAVEPOINT isola o erro no Postgres
        with pytest.raises(IntegrityError), conn.begin_nested():
            conn.execute(
                text("""
                    INSERT INTO produtos
                        (categoria_id, produto_nome, produto_descricao, quantidade)
                    VALUES (:cat, 'Quantidade invalida', 'teste', -1)
                """),
                {"cat": categoria_id},
            )

        with pytest.raises(IntegrityError), conn.begin_nested():
            conn.execute(
                text("""
                    INSERT INTO categorias (categoria_nome)
                    VALUES ('Categoria teste')
                """)
            )

        with pytest.raises(IntegrityError), conn.begin_nested():
            conn.execute(
                text("DELETE FROM categorias WHERE categoria_id = :id"),
                {"id": categoria_id},
            )
    finally:
        trans.rollback()  # nenhum dado de teste permanece


def test_modelos_sem_divergencia_com_banco(conn):
    # O Alembic nao compara CHECK constraints automaticamente;
    # elas sao validadas em test_tabelas_e_estrutura.
    ctx = MigrationContext.configure(
        conn, opts={"compare_type": True, "compare_server_default": True}
    )
    assert compare_metadata(ctx, Base.metadata) == []
