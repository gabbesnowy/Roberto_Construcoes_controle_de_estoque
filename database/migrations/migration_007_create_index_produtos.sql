-- Migration 007
-- index guluso ajuda banco burro a bancar melhor

CREATE UNIQUE INDEX uq_produto_nome ON produtos (LOWER(produto_nome));
CREATE INDEX idx_produtos_categoria_id ON produtos (categoria_id);

-- Eles me chamam de 007
-- 0 Codigos funcionais
-- 0 Testes realizados
-- 7 Erros criticos em produção