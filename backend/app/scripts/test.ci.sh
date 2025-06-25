#!/usr/bin/env bash
cd ..

set -a
source ./config/ci.env.sh
set +a

poetry run pytest -n ${CI_PARALLEL:-4} -s --cov=app --cov-report=term-missing app/tests
