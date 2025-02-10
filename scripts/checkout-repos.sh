#!/bin/bash
set -e

# Retrieve the parent directory of the current directory
BASE_REPO_DIR=$(dirname "$(pwd)")
ROOT_MODE=false
USED_OVERRIDE_REF=false

# Check if we are inside the frontend or backend repository using Git or directory names.
# This is to enable running end-to-end tests from the context of the current repository.
if [[ "$BASE_REPO_DIR" =~ "sds_scan_general_frontend" ]]; then
  echo "Running from frontend repo. Setting ENV to use parent frontend repo."
  FRONTEND_CONTEXT=".."  # We are already running from the frontend repo
  BACKEND_CONTEXT="./backend"  # Backend is a sibling directory in sds_scan_general_e2e
elif [[ "$BASE_REPO_DIR" =~ "sds_scan_general_server" ]]; then
  echo "Running from backend repo. Setting ENV to use parent backend repo."
  BACKEND_CONTEXT=".."  # We are already running from the backend repo
  FRONTEND_CONTEXT="./frontend"  # Frontend is a sibling directory in sds_scan_general_e2e
else
  # Default to the case where we're in sds_scan_general_e2e repo
  echo "Using as root repository. Setting ENV to checkout both frontend and backend."
  FRONTEND_CONTEXT="./frontend"
  BACKEND_CONTEXT="./backend"
  ROOT_MODE=true
fi

# Log the directories for clarity
echo "Frontend directory: $FRONTEND_CONTEXT"
echo "Backend directory: $BACKEND_CONTEXT"


# If running in submodule mode, there are 3 tiers of determining the commit hash:
# 1. The commit hash provided by the parent repository
# 2. The commit hashes already provided as env variables (typically provided by CI, set to the target branch)
# 3. The master branch
# Determine commit hash in submodule mode
if [ "$ROOT_MODE" = false ]; then
  if [ -f "$BASE_REPO_DIR/e2e.env" ]; then
    echo "Sourcing $BASE_REPO_DIR/e2e.env"
    source "$BASE_REPO_DIR/e2e.env"
    USED_OVERRIDE_REF=true
  elif [ -n "$E2E_FRONTEND_COMMIT" ] || [ -n "$E2E_BACKEND_COMMIT" ]; then
    echo "Using provided commit hashes"
    USED_OVERRIDE_REF=true
  else
    echo "Using branch name as commit hash"
    E2E_FRONTEND_COMMIT=origin/${GITHUB_HEAD_REF:-$(git -C "$BASE_REPO_DIR" rev-parse --abbrev-ref HEAD)}
    E2E_BACKEND_COMMIT=origin/${GITHUB_HEAD_REF:-$(git -C "$BASE_REPO_DIR" rev-parse --abbrev-ref HEAD)}
  fi
# Else, when running in standalone mode, either the user provided the commit ref envs
# or we prompt the user for the commit hash
elif [ -z "$E2E_FRONTEND_COMMIT" ] && [ -z "$E2E_BACKEND_COMMIT" ]; then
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
if [ "$FRONTEND_CONTEXT" = "./frontend" ]; then
  checkout_repo "$FRONTEND_CONTEXT" "${FRONTEND_CLONE_URL:-git@github.com:GoodMoneyger/sds_scan_general_frontend.git}" "$E2E_FRONTEND_COMMIT"
else
  echo "Skipping frontend repository checkout (already in use)."
fi

# Checkout backend repository
if [ "$BACKEND_CONTEXT" = "./backend" ]; then
  checkout_repo "$BACKEND_CONTEXT" "${BACKEND_CLONE_URL:-git@github.com:GoodMoneyger/sds_scan_general_server.git}" "$E2E_BACKEND_COMMIT"
else
  echo "Skipping backend repository checkout (already in use)."
fi

# Create an .env file in the current directory containing FRONTEND_CONTEXT and BACKEND_CONTEXT
echo "FRONTEND_CONTEXT=$FRONTEND_CONTEXT" > .env
echo "BACKEND_CONTEXT=$BACKEND_CONTEXT" >> .env
