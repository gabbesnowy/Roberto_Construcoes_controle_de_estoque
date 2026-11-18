-- Migration 005
-- Criação de index para facilitar queries e deletes

CREATE UNIQUE INDEX idx_administrador_nome_lower
    ON administradores (LOWER(administrador_nome));