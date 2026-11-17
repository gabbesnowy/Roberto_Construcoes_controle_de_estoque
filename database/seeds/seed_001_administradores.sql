-- SEEDS DE TESTER NÃO USAR EM PRODUÇÃO
-- variavel senha precisa ser em hash, para fins de teste essa senha não terá nenhum hash nela
INSERT INTO administradores (nome, senha) VALUES
    ('admin', 'senha_hash_muito_forte'),
    ('admin2', 'senha_hash_mais_forte_ainda');