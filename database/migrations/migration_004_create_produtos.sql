-- Migration 004:
-- Reforma de estrutura de banco de dados
-- Essa tabela é uma tabela mestre que armazena todos os produtos
-- a filtragem é feita atraves de 'categoria_id' que referncia a tabela de 'categorias'

CREATE TABLE produtos (
    produto_id SMALLINT GENERATED ALWAYS AS IDENTITY,
    categoria_id SMALLINT NOT NULL,
    produto_nome VARCHAR(50) NOT NULL,
    produto_descricao VARCHAR(500) NOT NULL,
    quantidade quantidade_nao_negativa NOT NULL,
    criado_em timestamptz NOT NULL DEFAULT NOW(),

    CONSTRAINT pk_produto_id
        PRIMARY KEY (produto_id),
    -- Constraint unique aqui ao invés da tabela para melhor ecalabilidade e manuntenção
    CONSTRAINT uq_produto_nome
        UNIQUE (produto_nome),
    CONSTRAINT fk_categoria_id
        FOREIGN KEY (categoria_id) REFERENCES categorias (categoria_id)
        ON DELETE RESTRICT ON UPDATE CASCADE
    
);