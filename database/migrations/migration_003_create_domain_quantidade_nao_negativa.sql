-- Migration 002:
-- Criação de regra que será obedecida por todas as tabelas
-- Essa regra é um chek que irá verificar se 'quantidade' é um numero positivo e não menor que 0
-- um constraint unique em na tabela 'produtos' seria melhor mas o design foi reciclado da
-- estrutura antiga.

CREATE DOMAIN quantidade_nao_negativa AS SMALLINT
    CONSTRAINT quantidade_nao_negativa_check CHECK (VALUE >= 0);