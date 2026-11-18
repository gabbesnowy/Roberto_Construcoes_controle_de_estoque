-- seed 003:
-- seeds de produtos pode ser usado em produção, consultar cliente.
-- talvez seja melhor deixar cliente popular elas.
-- 'categoria_id' referencia a chave primaria da tabela 'categorias'
-- Para inserir em uma categoria basta adicionar o id da categoria
-- que pode ser visto com um select query

INSERT INTO produtos (categoria_id, produto_nome, produto_descricao, quantidade) VALUES
(1, 'hidraulico1', 'descrição1', 10),
(1, 'hidraulico2', 'descrição2', 20),
(2, 'eletrico1', 'descrição3', 0),
(3, 'madeira1', 'madeira2', 30),
(4, 'ferramenta1', 'ferramenta_muito_boa', 3);