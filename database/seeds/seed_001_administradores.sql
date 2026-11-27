-- SEEDS DE TESTE NÃO USAR EM PRODUÇÃO
-- senha não contem hash, não usar em prod
-- variavel senha precisa ser em hash, para fins de teste essa senha não terá nenhum hash nela
INSERT INTO administradores (administrador_nome, senha_hash) VALUES
    ('admin', 'senha_hash_muito_forte'),
    ('admin2', 'senha_hash_mais_forte_ainda');