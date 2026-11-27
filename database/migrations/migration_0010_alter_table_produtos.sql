-- Migration 009:
-- Alteração de datatype de pk produto_id
-- Feito para prevenção de um bug que aconteceria em um caso de ponta
-- Adição de nova coluna que define a quantidade minima de itens, essa coluna é utilizada pelo sistema de alerta
-- Quantidades de itens abaixo ou igual a quantidade minima aciona o alerta

ALTER TABLE produtos ALTER COLUMN produto_id TYPE INT

ALTER TABLE produtos ADD COLUMN quantidade_minima TYPE quantidade_minima_nao_negativa;
ALTER TABLE produtos ADD CONSTRAINT uq_quantidade_minima_nao_negativa UNIQUE (quantidade_minima_nao_negativa);