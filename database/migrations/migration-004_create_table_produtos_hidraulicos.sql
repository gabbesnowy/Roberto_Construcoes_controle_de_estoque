-- Migration 004
-- Criação da tabela produtos_hidraulicos

CREATE TABLE produtos_hidraulicos(
    produto_hidraulico_id BIGINT GENERATED ALWAYS AS IDENTITY,
    nome VARCHAR(50) UNIQUE NOT NULL,
    descricao VARCHAR(300) UNIQUE NOT NULL,
    quantidade quantidade_nao_negativa NOT NULL,

    CONSTRAINT pk_produto_hidraulico_id
        PRIMARY KEY (produto_hidraulico_id)
);