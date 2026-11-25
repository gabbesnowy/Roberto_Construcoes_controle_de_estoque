#!/bin/bash
set -e

# Cria o banco de dados de teste se a variável estiver definida
if [ -n "$POSTGRE_TEST_DB" ]; then
    echo "Criando banco de dados de teste: $POSTGRE_TEST_DB"
    psql -v ON_ERROR_STOP=1 --username "$POSTGRES_USER" --dbname "$POSTGRES_DB" <<-EOSQL
        SELECT 'CREATE DATABASE $POSTGRE_TEST_DB'
        WHERE NOT EXISTS (SELECT FROM pg_database WHERE datname = '$POSTGRE_TEST_DB')\gexec
        GRANT ALL PRIVILEGES ON DATABASE $POSTGRE_TEST_DB TO $POSTGRES_USER;
EOSQL
fi
