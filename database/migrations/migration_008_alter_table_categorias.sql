-- Migration 008:
-- Mudar data type em categoria de smallint para int
-- datatype de smallint foi dado para economizar processamento,
-- mas agora modificado para prevenção de um caso de ponto ultravagabundo, int usado como substituto
-- se o cliente tiver 2,147,483,647 categorias ele merecer explodir

ALTER TABLE categorias ALTER COLUMN categoria_id TYPE INTEGER;