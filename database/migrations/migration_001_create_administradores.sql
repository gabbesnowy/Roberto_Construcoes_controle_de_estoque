-- Migration 001
-- Criação inicial da tabela adiministadores
-- senha é uma variavel que terá hash

CREATE TABLE administradores(
    administradores_id BIGINT GENERATED ALWAYS AS IDENTITY,
    nome VARCHAR(30) UNIQUE NOT NULL,
    senha VARCHAR(300) NOT NULL,

    CONSTRAINT pk_adiministradores_id
        PRIMARY KEY (administradores_id)
);