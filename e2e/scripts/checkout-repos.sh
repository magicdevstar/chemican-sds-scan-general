#!/bin/bash
set -e

# Retrieve the parent directory of the current directory
BASE_REPO_DIR=$(dirname "$(pwd)")
ROOT_MODE=false
USED_OVERRIDE_REF=false

# NOTE: The functionality to use ephemeral checkouts of the backend/frontend repos
# at specific commit refs is only meant for special use cases, e.g. when wanting
# to check the app at a specific point in time without disrupting your current setup.
# This feature is not required to run the end-to-end tests, as they use the currently
# checked out frontend and backend by default.
echo "Running in detached mode, checking out fresh backend and frontend repos."
FRONTEND_CONTEXT="./frontend"
BACKEND_CONTEXT="./backend"
ROOT_MODE=true

# When running in standalone mode, either the user provided the commit ref envs
# or we prompt the user for the commit hash
if [ "$ROOT_MODE" = true ] && [ -z "$E2E_FRONTEND_COMMIT" ] && [ -z "$E2E_BACKEND_COMMIT" ]; then
  echo
  echo -e "\033[1;34mEnter the commit ref for the backend (default 'master'):\033[0m"
  read -r backend_commit
  E2E_BACKEND_COMMIT=origin/${backend_commit:-master}
  echo -e "\033[1;34mEnter the commit ref for the frontend (default same as backend: $E2E_BACKEND_COMMIT):\033[0m"
  read -r frontend_commit
  if [ -z "$frontend_commit" ]; then
    E2E_FRONTEND_COMMIT=$E2E_BACKEND_COMMIT
  else
    E2E_FRONTEND_COMMIT=origin/$frontend_commit
  fi
  USED_OVERRIDE_REF=true
fi

checkout_repo() {
  local context=$1
  local repo_url=$2
  local commit_ref=$3
  local default_branch=${4:-origin/master}

  if [ "$commit_ref" = "." ]; then
    echo "Using local context for $context"
    eval "$context='.'"
    return
  fi

  if [ ! -d "$context" ]; then
    echo "Cloning repository: $repo_url into $context"
    git clone --recurse-submodules "$repo_url" "$context"
  fi

  git -C "$context" fetch origin
  git -C "$context" config --global advice.detachedHead false 

  echo
  echo "Attempting to check out $context at $commit_ref"
  if git -C "$context" rev-parse -q --verify "$commit_ref" > /dev/null; then
    git -C "$context" checkout "$commit_ref"
  elif [ "$USED_OVERRIDE_REF" = true ]; then
    echo "The commit ref was set explicitly to $commit_ref but could not be found on $context; exiting."
    exit 1
  elif [ -n "$GITHUB_BASE_REF" ] && git -C "$context" rev-parse -q --verify "origin/$GITHUB_BASE_REF" > /dev/null; then
    echo "Falling back to the merge target origin/$GITHUB_BASE_REF for $context"
    git -C "$context" checkout "origin/$GITHUB_BASE_REF"
  else
    echo "Falling back to default branch $default_branch for $context"
    git -C "$context" checkout "$default_branch"
  fi

  git -C "$context" submodule update --recursive --force
  git -C "$context" config --global --unset advice.detachedHead
}

# Checkout frontend repository
if [ "$E2E_FRONTEND_COMMIT" != "." ]; then
  checkout_repo "$FRONTEND_CONTEXT" "${FRONTEND_CLONE_URL:-git@github.com:GoodMoneyger/sds_scan_general_frontend.git}" "$E2E_FRONTEND_COMMIT"
else
  FRONTEND_CONTEXT='.'
fi

# Checkout backend repository
if [ "$E2E_BACKEND_COMMIT" != "." ]; then
  checkout_repo "$BACKEND_CONTEXT" "${BACKEND_CLONE_URL:-git@github.com:GoodMoneyger/sds_scan_general_server.git}" "$E2E_BACKEND_COMMIT"
else
  BACKEND_CONTEXT='.'
fi

# Create an .env file in the current directory containing FRONTEND_CONTEXT and BACKEND_CONTEXT
echo "FRONTEND_CONTEXT=./e2e/$FRONTEND_CONTEXT" > .env
echo "BACKEND_CONTEXT=./e2e/$BACKEND_CONTEXT" >> .env
