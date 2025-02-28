#!/bin/bash

set -e

source test-db.env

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
