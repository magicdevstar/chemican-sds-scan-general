// Test for SDS hash copy functionality
// This test is more of a sanity check to confirm the operation of whole flow of the hash copy functionality.
// It is ment to check the frontend hash caluculation, backend hash compare with exsisting sds files, and if match is found
// copy that data to the new sds file.
// In the test we only check a few fields to confirm the data is copied correctly (full data copy is tested on the backend).
// What this test does
// 1. Reset the database to known state via seeding
// 2. Update the SDS hash value for 都市ガス 13A.pdf before running the test (assume this data is created via seeding, the hash value is from hash_copy_test_confirm.pdf)
// 3. Upload the file hash_copy_test_confirm.pdf
// 4. Check if the data is copied correctly

describe('SDS Hash Copy Tests', () => {
  beforeEach(() => {
    // Reset the database to known state
    cy.dropAndSeedDb();
    resetTestDbSequencesAndSdsHash();
    handleResizeObserverErrors();
  });

  it('should copy data from existing SDS when uploading file with same hash', () => {
    setupSdsUploadMocks();

    cy.login();
    uploadAndNavigate('hash_copy_test_confirm.pdf');

    cy.findByTextContent(/hash_copy_test_confirm.pdf/).click();
    assertData();
  });
});

function uploadAndNavigate(fileName) {
  cy.visit('/#/dashboard/sds/upload');

  cy.findByTextContent(/PDFをアップロード/).should('be.visible');
  cy.findByTextContent(/ファイルを選択してアップロード/).should('be.visible');

  cy.get('input[type="file"]').should('exist');
  cy.get('input[type="file"]').selectFile(
    'cypress/fixtures/files/' + fileName,
    { force: true }
  );

  cy.findByTextContent(fileName).should('be.visible');
  cy.findByTextContent(/下記ファイルをアップロードしてよろしいですか？/).should(
    'be.visible'
  );
  cy.findByRole('button', { name: /登録/ }).click();
  cy.findByTextContent('分析ステータス').should('be.visible');
}

function assertData() {
  cy.get('.v-navigation-drawer', { timeout: 20000 }).should('be.visible');
  cy.get('.v-tabs', { timeout: 15000 }).should('be.visible');
  cy.get('.v-navigation-drawer', { timeout: 15000 }).should('be.visible');

  cy.get('.v-navigation-drawer').within(() => {
    cy.findByText(/四国ガス株式会社/).should('exist');
    cy.findByText(/愛媛県今治市南大門町二丁目2番地の4/).should('exist');
    cy.findByText(/0898-32-4500, 089-945-1211/).should('exist');
    cy.findByText(/高圧ガス/).should('exist');
    cy.findByText(/Flammable liquids/).should('exist');
    cy.findByText(/感嘆符/).should('exist');
    cy.findByText(/Danger/).should('exist');
    cy.findByText(/74-82-8/).should('exist');
    cy.findByText(/都市ガス13A/).should('exist');
    cy.findByText(/TLV-STEL/).should('exist');
    cy.findByText(/500ppm/).should('exist');
    cy.findByText(/空気より軽い気体で単純窒息性ガス（都市ガス 13A）/).should(
      'exist'
    );
    cy.findByText(/大気汚染防止法/).should('exist');
  });
}

function resetTestDbSequencesAndSdsHash() {
  // Update the SDS hash value for 都市ガス 13A.pdf before running the test (assume this data is created via seeding)
  // The hash value inserted here is the hash that would be created when uploading hash_copy_test_confirm.pdf
  cy.runSql(
    `UPDATE public.sds SET hash_value = '102eb39f367d4793a33bee57c25b60a6e10b3e16c1d6897941ab14b2b1413599' WHERE replaced_name = '都市ガス 13A.pdf';`
  );
  // This is needed, becuase there is a exsisting  backend bug
  // https://github.com/GoodMoneyger/sds_scan_general/pull/1022
  cy.runSql(
    "SELECT setval('sds_section1_manufacturer_id_seq', COALESCE((SELECT MAX(id) FROM sds_section1_manufacturer), 1), true);"
  );
  cy.runSql(
    "SELECT setval('sds_section3_material_id_seq', COALESCE((SELECT MAX(id) FROM sds_section3_material), 1), true);"
  );
}

function handleResizeObserverErrors() {
  // Prevent ResizeObserver errors from failing the test
  // These errors are common with PDF viewers and don't affect functionality
  Cypress.on('uncaught:exception', (err) => {
    if (err.message.includes('ResizeObserver')) {
      // Returning false prevents Cypress from failing the test
      return false;
    }
    // We still want to fail on other exceptions
    return true;
  });
}

function setupSdsUploadMocks() {
  // Mock backend services for file upload
  cy.setBackendMocks({
    // Activate the google cloud storage mock
    'app.crud.crud_storage.put_signed_url':
      'http://localhost:8000/mock-gcs-url',
    // Mock the slack notification request
    'requests.post': { status: 'success' },
    'app.core.auth.get_clerk_users_by_uuid': [],
  });

  // Intercept the mocked gcs upload request
  cy.intercept('PUT', 'http://localhost:8000/mock-gcs-url', {
    statusCode: 200,
    body: {
      message: 'File uploaded successfully',
    },
  }).as('uploadRequest');

  // Intercept PDF retrieval for viewing
  cy.intercept('GET', 'http://localhost:8000/api/v1/companies/*/sds/*/pdf', {
    fixture: 'files/hash_copy_test_confirm.pdf',
  }).as('pdfRequest');
}

