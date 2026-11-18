-- Migration 005
-- Criação da tabela todos_produtos

CREATE TABLE todos_produtos (
    produto_id BIGINT GENERATED ALWAYS AS IDENTITY,
    produto_eletrico_id BIGINT UNIQUE,
    produto_hidraulico_id BIGINT UNIQUE,
    nome VARCHAR(50) UNIQUE NOT NULL,
    descricao VARCHAR(300) UNIQUE NOT NULL,
    quantidade quantidade_nao_negativa NOT NULL,

    CONSTRAINT pk_todos_produtos_id 
        PRIMARY KEY (id_todos_produtos),

    CONSTRAINT fk_todos_produtos_eletrico 
        FOREIGN KEY (produto_eletrico_id) 
        REFERENCES produtos_eletricos(produto_eletrico_id) 
        ON DELETE RESTRICT,

    CONSTRAINT fk_todos_produtos_hidraulico 
        FOREIGN KEY (produto_hidraulico_id) 
        REFERENCES produtos_hidraulicos(produto_hidraulico_id) 
        ON DELETE RESTRICT,

    CONSTRAINT chk_origem_produto 
        CHECK (
            (produto_eletrico_id IS NOT NULL AND produto_hidraulico_id IS NULL) OR 
            (produto_eletrico_id IS NULL AND produto_hidraulico_id IS NOT NULL)
        )
);