-- Migration 005
-- Criação da tabela todos_produtos

CREATE TABLE todos_produtos (
    id_todos_produtos BIGINT GENERATED ALWAYS AS IDENTITY,
    id_eletricos BIGINT,
    id_hidraulica BIGINT,
    nome VARCHAR(50) NOT NULL,
    descricao VARCHAR(300) NOT NULL,
    quantidade quantidade_nao_negativa NOT NULL,

    CONSTRAINT pk_todos_produtos_id 
        PRIMARY KEY (id_todos_produtos),

    CONSTRAINT fk_todos_produtos_eletrico 
        FOREIGN KEY (id_eletricos) 
        REFERENCES produtos_eletricos(produto_eletrico_id) 
        ON DELETE CASCADE,

    CONSTRAINT fk_todos_produtos_hidraulico 
        FOREIGN KEY (id_hidraulica) 
        REFERENCES produtos_hidraulicos(produto_hidraulico_id) 
        ON DELETE CASCADE,

    CONSTRAINT chk_origem_produto 
        CHECK (
            (id_eletricos IS NOT NULL AND id_hidraulica IS NULL) OR 
            (id_eletricos IS NULL AND id_hidraulica IS NOT NULL)
        )
);