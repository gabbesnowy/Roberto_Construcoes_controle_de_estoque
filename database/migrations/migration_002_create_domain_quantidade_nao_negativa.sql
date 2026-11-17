-- Migration 002:
-- Criação de regra que será obedecida por todas as tabelas
-- Essa regra é um chek que irá verificar se 'quantidade' é um numero positivo acima de 0

CREATE DOMAIN quantidade_nao_negativa AS SMALLINT
    CONSTRAINT quantidade_nao_negativa_check CHECK(VALUE >= 0);