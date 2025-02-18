# Chemican End-to-End Testing Suite 🔬

## [日本語のREADMEはこちら](README.ja.md)

This repository is designed for end-to-end testing of the SDS Scan application, which includes checking out frontend (`sds_scan_general_frontend`) and backend (`sds_scan_general_server`) automatically at specified commits. The setup uses Docker and Cypress to facilitate testing.

## Prerequisites

- Docker and Docker Compose installed on your machine.
- Node.js and Yarn installed for managing dependencies.
- `gcloud` CLI installed and authenticated with the `sds_scan` project.
- Ensure all branch names of connected features match across repositories for cross-repository testing.
- **Stop all local services running on ports 5432 (postgres), 8080 (frontend), and 8000 (backend)**.

## Workflow (please read carefully)

### When working on a feature in the `sds_scan_general_frontend` or `sds_scan_general_server` repositories

If you're working on features within the [frontend](https://github.com/GoodMoneyger/sds_scan_general_frontend) or [backend](https://github.com/GoodMoneyger/sds_scan_general_server) repositories that require modifications to the end-to-end tests, follow this workflow:

1. On your local frontend/backend repo, make sure you're on the branch you want to modify the e2e tests for.
2. Ensure you have checked out submodules by running `git submodule update --init --recursive`.
3. Enter the `e2e` directory and follow the [Setup](#setup) instructions, or run `yarn setup:update` if you have already run the setup.
4. Make changes to the tests and run them using `yarn cy:open` or `yarn cy:run`.
5. Once done, commit them and make a PR to this repository.
6. Set the e2e submodule commit of the frontend/backend repository to the commit hash of the PR branch.
7. Run the tests in the CI/CD pipeline to ensure they pass.
8. Once all PRs are approved and green, merge the PR in this repository.
9. Right thereafter, update the e2e submodule in the frontend or backend repository to the latest commit hash just before merging the PR in the frontend/backend repository.

It's important to synchronize merges between the frontend/backend repositories and this repository since the tests are interdependent based on branch names.

**Please also check how the [commit hash is determined](#how-does-the-setup-determine-the-commit-hash-to-checkout) when running the tests in CI/CD pipelines.**

## Setup

1. **Install Dependencies**

   Use Yarn to install the necessary dependencies.

   ```bash
   yarn install
   ```

2. **Setup Environment**

   Run the setup script to checkout the necessary repositories and set up the environment.

   ```bash
   yarn setup
   ```

   > **Note:** Usually, you would automatically checkout this repository as a submodule in the `sds_scan_general_frontend` and `sds_scan_general_server` repositories. But it is also possible to run it as a standalone setup. In this case, the setup will ask you to specify the commit hash to checkout for the frontend and backend repositories, e.g. `release/xxxxxx`.

3. **Start Services**

   Start the Docker services.

   ```bash
   yarn start
   ```

   You should now be able to access the local Chemican app at http://localhost:8080, using the username `test+client@example.com` and password `Test1!Test1!`.

   > **Note:** This is just an alias for `docker-compose up -d backend frontend`. If you're already running a postgres database on port 5432, you may need to stop it before running the services, eg. via `brew services stop postgresql`. Similarly, if you're running a frontend or backend server locally on port 8080 or 8000, you may need to stop them before running the services.

## Running Tests

- **Open Cypress**

  To open the Cypress test runner, use:

  ```bash
  yarn cy:open
  ```

- **Run Cypress Tests**

  To run the Cypress tests in headless mode, use:

  ```bash
  yarn cy:run
  ```

## Maintaining the setup

- **Update Repositories**

  To update the repositories to the latest commit hash and reinitialize the DB and its seed, run the following command:

  ```bash
  yarn setup:update
  ```

  > **Note:** The frondend/backend repositories have to be clean for this command to work. Also, this command will drop your existing database and reinitialize it with the seed data.

  **Updating the database seed**

  The above command will take care of updating the database seed as well. If you want to update the database seed manually, you can run the following command:

  ```bash
  yarn db:init
  ```

  > **Note:** This command will drop your existing database and reinitialize it with the seed data.

## Test conventions

### Folder Structure

- **Test Files**: Test files are located in the `cypress/e2e` directory.
- **Test Data**: Test data is located in the `cypress/fixtures` directory.
- **Custom Commands**: Custom commands are located in the `cypress/support` directory.

### Writing tests

- **Testing library**: We use the `cypress-testing-library` for writing tests.
  - Please make sure to read up the philosophy of [Cypress Testing Library](https://testing-library.com/docs/cypress-testing-library/intro) before writing tests.
  - Use `cy.findBy*` commands instead of `cy.get` for better test readability and compatibility.
- **Custom Commands**: We have a few custom commands to help with testing.
  - Coming soon!
- **Test Data**: Use the test data in the `cypress/fixtures` directory for your tests and structure it by the page or feature you are testing.

## Docker Services

The setup includes the following Docker services:

- **Frontend**: Runs the frontend application.
- **Backend**: Runs the backend application.
- **Database**: A PostgreSQL database for testing, invoked via `sds_scan_database` submodule of `sds_scan_general_server` (checked out into `./backend`).
- **Database App**: Handles database migrations and initialization via `sds_scan_database` submodule of `sds_scan_general_server` (checked out into `./backend`).

## Under the Hood

The setup has two usage scenarios:

### As a submodule of `sds_scan_general_server` or `sds_scan_general_frontend`

In this mode, the repository is checked out as a submodule of the frontend or backend repository. Based on which parent repository it is a submodule of, the `.env` file is generated with paths to the parent repository as well as checking out the other repository locally.
Please see [#Notes](#Notes) for more information on how the commit hash is determined.
This mode is the default scenario and is used to run the tests in the context of the parent repository as well as in CI/CD pipelines.

### Standalone

In standalone mode, the setup checks out the frontend and backend repositories into the `./frontend` and `./backend` directories, respectively, at a specified commit hash (or `main`) by default.

## Configuration

- **Docker Compose**: The `docker-compose.yml` file defines the services and their configurations.
- **Environment Variables**: The `.env` file is generated during setup and contains paths for frontend and backend contexts, based on whether you run the tests as a submodule or standalone.

## How does the setup determine the commit hash to checkout?

In CI, the tests are run in the context of the parent repository. The commit hash to checkout the other repo is chosen in the following order, whichever is available:

- 1. Branch with the same name as the parent repository's branch. (e.g. `feature/xxxxxx` in `sds_scan_general_frontend` will checkout `feature/xxxxxx` in `sds_scan_general_server`).
- 2. The merge target of the PR that the test is running for (e.g. `release/xxxxxx` in `sds_scan_general_frontend` will checkout `release/xxxxxx` in `sds_scan_general_server`).
- 3. The `main` branch.

You can check the exact commit hash that was used by checking the `Initialize e2e setup` step in the workflow run. This is useful if you see different results of the test when running locally and in CI.


### Working on cross-repository features

The idea of choosing the commit ref is to use convention over configuration. By convention, connected feature branches across repositories should have the same name. This way, you can run the tests in the context of the feature branch across repositories without having to specify the commit hash manually.
