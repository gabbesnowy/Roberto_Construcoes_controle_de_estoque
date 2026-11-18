-- Migration 001
-- Criação inicial da tabela adiministadores
-- senha é uma variavel que terá hash

CREATE TABLE administradores (
    administrador_id SMALLINT GENERATED ALWAYS AS IDENTITY,
    administrador_nome VARCHAR(30) NOT NULL,
    senha_hash VARCHAR(300) NOT NULL,
    criado_em TIMESTAMPTZ DEFAULT NOW(),

    CONSTRAINT pk_administradores_id
        PRIMARY KEY (administrador_id),
    CONSTRAINT uq_administrador_nome
        UNIQUE (administrador_nome)
);