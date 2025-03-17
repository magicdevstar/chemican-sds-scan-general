# Chemican End-to-End Testing Suite 🔬

## [日本語のREADMEはこちら](README.ja.md)

This setup is designed for end-to-end testing of the sds_scan_general application. It uses Docker and Cypress to facilitate testing.

## Prerequisites

- Docker and Docker Compose installed.
- Node.js and npm installed.
- `gcloud` CLI installed and authenticated with the `sds_scan` project.
- **Stop all local services running on ports 5432 (postgres), 8080 (frontend), and 8000 (backend)**.

> [!NOTE]  
> All commands here are meant to be run from the `e2e` directory. You can also run all commands from the root directory by prefixing them with `npm run e2e`, eg. `npm run e2e docker up`.

## Setup

  > [!TIP]
  > The root directory commands `npm run init` or `npm run e2e:init` will take care of the following steps for you. If you have run these already, you can skip this section.

1. **Install Dependencies**

   Use npm to install the necessary dependencies.

   ```bash
   npm install
   ```

2. **Setup Environment**

   Run the setup script to checkout the necessary repositories and set up the environment.

   ```bash
   npm run setup
   ```

## Running the test docker setup

3. **Start Services**

   Start the Docker services.

   ```bash
   npm run docker up general_frontend general_server
   ```

   You should now be able to access the local Chemican app at http://localhost:8080, using the username `test+client@example.com` and password `Test1!Test1!`.

   > [!NOTE]
   > This is just an alias for `docker-compose up -f ../docker-compose.yml -f ../docker-compose.e2e.yml -d general_frontend general_server`. If you're already running a postgres database on port 5432, you may need to stop it before running the services, eg. via `brew services stop postgresql`. Similarly, if you're running a frontend or backend server locally on port 8080 or 8000, you may need to stop them before running the services.

## Running Tests

- **Open Cypress**

  Once the docker containers are up, to open the Cypress test runner, use:

  ```bash
  npm run cy:open
  ```

- **Run Cypress Tests**

  To run the Cypress tests in headless mode, use:

  ```bash
  npm run cy:run
  ```

## Maintaining the setup

  **Updating the database seed**

  The above command will take care of updating the database seed as well. If you want to update the database seed manually, you can run the following command:

  ```bash
  npm run db:init
  ```

  > [!NOTE] 
  > This command will drop your existing e2e database and reinitialize it with the newly generated seed data. Since the e2e and dev databases are separate, this will not affect your dev database.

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
