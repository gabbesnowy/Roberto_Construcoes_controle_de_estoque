-- Migration 009:
-- Criação de dominio que será utilzado pela tabela produtos
-- quantidade_minima é uma variavel que irá definiar a quantidade minima de produtos necessários para acionar um alerta
-- Esse dominio verifica se essa quantidade minima é positiva, recusando valores negativos e valores 0

CREATE DOMAIN quantidade_minima_nao_negativa AS INTEGER CONSTRAINT chk_quantidade_minima_nao_negativa CHECK (VALUE >= 0);