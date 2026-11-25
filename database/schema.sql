-- schema.sql
-- MIGRATIONS 001-007 na ordem de dependencia.



-- MIGRATION 001: tabela administradores
-- senha e uma variavel que tera hash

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


-- MIGRATION 002: tabela categorias
-- Somente armazena a categoria do item. Nova categoria = novo INSERT.

CREATE TABLE categorias (
    categoria_id INT GENERATED ALWAYS AS IDENTITY,
    categoria_nome VARCHAR(50) NOT NULL,

    CONSTRAINT pk_categoria_id
        PRIMARY KEY (categoria_id),
    CONSTRAINT uq_categoria_nome
        UNIQUE (categoria_nome)
);

-- MIGRATION 003: domain quantidade_nao_negativa
-- Regra obedecida por todas as tabelas: quantidade >= 0
CREATE DOMAIN quantidade_nao_negativa AS BIGINT
    CONSTRAINT quantidade_nao_negativa_check CHECK (VALUE >= 0);

-- MIGRATION 009: create domain quantdade_minima_nao_negativa
CREATE DOMAIN quantidade_minima_nao_negativa AS INT
    CONSTRAINT quantidade_minima_nao_negativa_check CHECK (VALUE >= 0);

-- MIGRATION 004: tabela produtos (tabela mestre)
-- Filtragem por categoria_id -> categorias

CREATE TABLE produtos (
    produto_id INT GENERATED ALWAYS AS IDENTITY,
    categoria_id INT NOT NULL,
    produto_nome VARCHAR(50) NOT NULL,
    produto_descricao VARCHAR(500) NOT NULL,
    quantidade quantidade_nao_negativa NOT NULL,
    quantidade_minima quantidade_minima_nao_negativa NOT NULL,
    criado_em TIMESTAMPTZ NOT NULL DEFAULT NOW(),

    CONSTRAINT pk_produto_id
        PRIMARY KEY (produto_id),
    CONSTRAINT uq_produto_nome
        UNIQUE (produto_nome),
    CONSTRAINT fk_categoria_id
        FOREIGN KEY (categoria_id) REFERENCES categorias (categoria_id)
        ON DELETE RESTRICT ON UPDATE CASCADE
);


-- MIGRATION 005: index administradores

CREATE UNIQUE INDEX idx_administrador_nome_lower
    ON administradores (LOWER(administrador_nome));


-- MIGRATION 006: index categorias

CREATE UNIQUE INDEX idx_categoria_nome_lower
    ON categorias (LOWER(categoria_nome));


-- MIGRATION 007: index produtos

CREATE UNIQUE INDEX idx_produto_nome_lower
    ON produtos (LOWER(produto_nome));
CREATE INDEX idx_produtos_categoria_id
    ON produtos (categoria_id);


-- SEEDS TESTE, NÃO USAR EM PRODUÇÃO!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!


-- seed_001: administradores (senha SEM hash, apenas teste)
INSERT INTO administradores (administrador_nome, senha_hash) VALUES
    ('admin', 'senha_hash_muito_forte'),
    ('admin2', 'senha_hash_mais_forte_ainda');

-- seed_002: categorias
INSERT INTO categorias (categoria_nome) VALUES
    ('Hidraulicos'),
    ('Eletricos'),
    ('Construções'),
    ('Ferramentas');

-- seed_003: produtos
INSERT INTO produtos (categoria_id, produto_nome, produto_descricao, quantidade, quantidade_minima) VALUES
    (1, 'hidraulico1', 'descrição1', 10, 5),
    (1, 'hidraulico2', 'descrição2', 20, 4),
    (2, 'eletrico1',  'descrição3', 0, 3),
    (3, 'madeira1',   'madeira2',   30, 2),
    (4, 'ferramenta1','ferramenta_muito_boa', 3, 1);
