-- Migration 002:
-- Tabela de categoria que somente armazena a categoria do item
-- Feita dessa maneira para melhor escalabilidade
-- Para adicionar uma nova categoria de itens basta apenas uma INSERT nessa tabela
-- Permite sincronia com tabela 'produtos'

CREATE TABLE categorias (
    categoria_id SMALLINT GENERATED ALWAYS AS IDENTITY,
    categoria_nome VARCHAR(50) NOT NULL,
    
    CONSTRAINT pk_categoria_id
        PRIMARY KEY (categoria_id),
    -- Contraint unique aqui ao invés da tabela para melhor ecalabilidade e manuntenção
    CONSTRAINT uq_categoria_nome
        UNIQUE (categoria_nome)
);