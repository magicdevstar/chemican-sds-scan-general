#!/bin/bash
set -e

# This script is run as part of the docker compose testing setup.

# Create the test databases
psql -v ON_ERROR_STOP=1 --username "$POSTGRES_USER" --dbname "$POSTGRES_DB" <<-EOSQL
    CREATE DATABASE app_test_gw0;
    CREATE DATABASE app_test_gw1;
    CREATE DATABASE app_test_gw2;
    CREATE DATABASE app_test_gw3;
    GRANT ALL PRIVILEGES ON DATABASE app_test_gw0 TO postgres;
    GRANT ALL PRIVILEGES ON DATABASE app_test_gw1 TO postgres;
    GRANT ALL PRIVILEGES ON DATABASE app_test_gw2 TO postgres;
    GRANT ALL PRIVILEGES ON DATABASE app_test_gw3 TO postgres;
EOSQL
