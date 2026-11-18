-- Migration 003
-- Criação da tabela produtos_eletricos

CREATE TABLE produtos_eletricos(
    produto_eletrico_id BIGINT GENERATED ALWAYS AS IDENTITY,
    nome VARCHAR(50) UNIQUE NOT NULL,
    descricao VARCHAR(300) UNIQUE NOT NULL,
    quantidade quantidade_nao_negativa NOT NULL,

    CONSTRAINT pk_produto_eletrico_id
        PRIMARY KEY (produto_eletrico_id)
);