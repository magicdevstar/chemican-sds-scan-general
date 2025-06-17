#!/bin/bash

set -e

SDS_SCAN_DB_HOST=${SDS_SCAN_DB_HOST:-"general_database:5432"}
SDS_SCAN_DB_USER_NAME=${SDS_SCAN_DB_USER_NAME:-"postgres"}
SDS_SCAN_DB_PASSWORD=${SDS_SCAN_DB_PASSWORD:-"postgres"}
SDS_SCAN_DB_DATABASE=${SDS_SCAN_DB_DATABASE:-"app_e2e_tests"}

# File to restore
DUMP_FILE="seed.sql" # Change to backup.dump if using a custom format

# Terminate active connections
PGPASSWORD=$SDS_SCAN_DB_PASSWORD psql -U $SDS_SCAN_DB_USER_NAME -h localhost $QUIET -c "
SELECT pg_terminate_backend(pg_stat_activity.pid)
FROM pg_stat_activity
WHERE pg_stat_activity.datname = '$SDS_SCAN_DB_DATABASE'
  AND pid <> pg_backend_pid();"

# Drop the database
PGPASSWORD=$SDS_SCAN_DB_PASSWORD psql -U $SDS_SCAN_DB_USER_NAME -h localhost -q -c "DROP DATABASE IF EXISTS $SDS_SCAN_DB_DATABASE;"

# Recreate the database
PGPASSWORD=$SDS_SCAN_DB_PASSWORD psql -U $SDS_SCAN_DB_USER_NAME -h localhost -q -c "CREATE DATABASE $SDS_SCAN_DB_DATABASE;"

PGPASSWORD=$SDS_SCAN_DB_PASSWORD psql -U $SDS_SCAN_DB_USER_NAME -h localhost -d $SDS_SCAN_DB_DATABASE -q -f $DUMP_FILE
