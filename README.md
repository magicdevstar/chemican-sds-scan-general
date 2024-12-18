# Chemican End-to-End Testing Suite 🔬

This repository is designed for end-to-end testing of the SDS Scan application, which includes checking out frontend (`sds_scan_general_frontend`) and backend (`sds_scan_general_server`) automatically at specified commits components. The setup uses Docker and Cypress to facilitate testing.

## Prerequisites

- Docker and Docker Compose installed on your machine.
- Node.js and Yarn installed for managing dependencies.
- `gcloud` CLI installed and authenticated with the `sds_scan` project.

## Setup

   > Note: Usually, you would automatically checkout this repository as a submodule in the `sds_scan_general_frontend` and `sds_scan_general_server` repositories. But it is also possible to run it as a standalone setup.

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

    > Note: By default, this setup will use the [environment for the end-to-end tests](backend.env), which mock most API keys and secrets. You should use this environment if you are developing end-to-end tests and [build mocks for **external** APIs](https://docs.cypress.io/app/guides/network-requests) whenever possible. This ensures that the tests are not dependent on external services and are more reliable. If you want to run the test setup using development ENV (which uses real API keys and secrets), you can run `(cd backend/backend/app/scripts/ && ./update_env_dev.sh)` and replace `backend.env` with `backend/backend/app/.env`.

3. **Start Services**

   Start the Docker services using Docker Compose.

   ```bash
   docker-compose up -d
   ```

   > Note: If you're already running a postgres database on port 5432, you may need to stop it before running the services, eg. via `brew services stop postgresql`. Similarly, if you're running a frontend or backend server locally on port 8080 or 8000, you may need to stop them before running the services.

4. **Create your initial database seed**

   Once the docker containers are up, run the following command to create the initial database seed:

   ```bash
   yarn db:dump
   ```

   > Note: The end-to-end tests will use the dump file to seed the database before running the tests, so make sure to run this command on a cleanly initialized database before running the tests. Optionally, you can also manually run `yarn db:restore` to reset the database to the initial state.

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
- **Database App**: Handles database migrations and initialization.

## Under the Hood

The setup has two usage scenarios:

### As a submodule of `sds_scan_general_server` or `sds_scan_general_frontend`

In this mode, the repository is checked out as a submodule of the frontend or backend repository. Based on which parent repository it is a submodule of, the `.env` file is generated with paths to the parent repository as well as checking out the other repository locally.
Please see [#Notes](#Notes) for more information on how the commit hash is determined.
This mode is the default scenario and is used to run the tests in the context of the parent repository as well as in CI/CD pipelines.

### Standalone

In standalone mode, the setup checks out the frontend and backend repositories into the `./frontend` and `./backend` directories, respectively, at a specified commit hash (or `master`) by default. The `.env` file is generated with paths to these directories.

## Configuration

- **Docker Compose**: The `docker-compose.yml` file defines the services and their configurations.
- **Environment Variables**: The `.env` file is generated during setup and contains paths for frontend and backend contexts, based on whether you run the tests as a submodule or standalone.

## Notes

- The script determines the commit hash to checkout in the following order:
  1. (When used as submodule) If `../e2e.env` file is present, it uses the `E2E_FRONTEND_COMMIT` and `E2E_BACKEND_COMMIT` values from it.
  2. If environment variables `E2E_FRONTEND_COMMIT` and `E2E_BACKEND_COMMIT` are set, it uses those.
  3. If neither of the above is available, it defaults to using the current branch name as the commit ref.
  4. If the specified commit hash or branch name does not exist, it falls back to the `master` branch.
- You can run the `yarn setup:checkout` script multiple times to update the repositories to the applicable commit hash.

### Working on cross-repository features

The idea of choosing the commit ref is to use convention over configuration. By convention, connected feature branches across repositories should have the same name. This way, you can run the tests in the context of the feature branch across repositories without having to specify the commit hash manually.
