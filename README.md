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

If you're working on features within the frontend/backend repositories that require modifications to the end-to-end tests, follow this workflow:

0. Make sure you're on the branch you want to modify the e2e tests for in your local frontend/backend repository.
1. Ensure you have checked out submodules by running `git submodule update --init --recursive`.
2. Enter the `e2e` directory and follow the [Setup](#setup) instructions, or run `yarn setup:update` if you have already run the setup.
3. Make changes to the tests and run them using `yarn cy:open` or `yarn cy:run`.
4. Once done, commit them and make a PR to this repository.
5. Set the e2e submodule commit of the frontend/backend repository to the commit hash of the PR branch.
6. Run the tests in the CI/CD pipeline to ensure they pass.
7. One all PRs are approved and green, merge the PR in this repository.
8. Right thereafter, update the e2e submodule in the frontend or backend repository to the latest commit hash just before merging the PR in the frontend/backend repository.

It's important to synchronize merges between the frontend/backend repositories and this repository since the tests are interdependent based on branch names.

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

   > **Note:** By default, this setup will use the [environment for the end-to-end tests](backend.env), which mock most API keys and secrets. You should use this environment if you are developing end-to-end tests and [build mocks for **external** APIs](https://docs.cypress.io/app/guides/network-requests) whenever possible. This ensures that the tests are not dependent on external services and are more reliable. If you want to run the test setup using development ENV (which uses real API keys and secrets), you can run `(cd backend/backend/app/scripts/ && ./update_env_dev.sh)` and replace `backend.env` with `backend/backend/app/.env`.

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

In standalone mode, the setup checks out the frontend and backend repositories into the `./frontend` and `./backend` directories, respectively, at a specified commit hash (or `master`) by default.

## Configuration

- **Docker Compose**: The `docker-compose.yml` file defines the services and their configurations.
- **Environment Variables**: The `.env` file is generated during setup and contains paths for frontend and backend contexts, based on whether you run the tests as a submodule or standalone.

## Notes

- The script determines the commit hash to checkout in the following order:
  1. (When used as submodule) If `../e2e.env` file is present, it uses the `E2E_FRONTEND_COMMIT` and `E2E_BACKEND_COMMIT` values from it.
  2. If environment variables `E2E_FRONTEND_COMMIT` and `E2E_BACKEND_COMMIT` are set, it uses those.
  3. If neither of the above is available, it defaults to using the current branch name as the commit ref.
  4. If the specified commit hash or branch name does not exist, it falls back to the `master` branch.

### Working on cross-repository features

The idea of choosing the commit ref is to use convention over configuration. By convention, connected feature branches across repositories should have the same name. This way, you can run the tests in the context of the feature branch across repositories without having to specify the commit hash manually.
