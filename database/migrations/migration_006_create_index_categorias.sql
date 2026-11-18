-- Migration 006
-- Criar index facilita a vida

CREATE UNIQUE INDEX idx_categoria_nome_lower
    ON categorias (LOWER(categoria_nome));