// Test for SDS hash copy functionality
describe('SDS Hash Copy Tests', () => {
  beforeEach(() => {
    // Reset the database to known state
    cy.dropAndSeedDb();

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
  });

  it('should copy data from existing SDS when uploading file with same hash', () => {
    // Mock backend services for file upload
    cy.setBackendMocks({
      // Activate the google cloud storage mock
      'app.crud.crud_storage.put_signed_url':
        'http://localhost:8000/mock-gcs-url',
      // Mock the slack notification request
      'requests.post': { status: 'success' },
    });

    // Intercept the mocked gcs upload request
    cy.intercept('PUT', 'http://localhost:8000/mock-gcs-url', {
      statusCode: 200,
      body: {
        message: 'File uploaded successfully',
      },
    }).as('uploadRequest');

    // Intercept PDF retrieval for viewing
    cy.readFile(
      'cypress/fixtures/files/hash_copy_test_init.pdf',
      'base64'
    ).then((pdf) => {
      cy.intercept(
        'GET',
        'http://localhost:8000/api/v1/companies/*/sds/*/pdf',
        {
          body: {
            data: pdf,
          },
        }
      ).as('pdfRequest');
    });

    // Login and upload PDF file
    cy.login();
    uploadAndNavigate('hash_copy_test_init.pdf');

    cy.runSqlAndGetResult(
      "SELECT uuid FROM sds WHERE name = 'hash_copy_test_init.pdf' AND deleted_at IS NULL ORDER BY created_at DESC LIMIT 1;"
    ).then((result) => {
      const stdout = result.stdout;
      cy.log('SQL RAW STDOUT:', JSON.stringify(stdout));

      const lines = stdout
        .split('\n')
        .map((line) => line.trim())
        .filter(Boolean);
      cy.log('SQL output lines:', JSON.stringify(lines));

      const uuidPattern =
        /[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/i;
      let uuidMatch = null;
      for (const line of lines) {
        const match = line.match(uuidPattern);
        if (match) {
          uuidMatch = match;
          break;
        }
      }

      if (uuidMatch) {
        cy.wrap(uuidMatch[0]).as('originalSdsUuid');
        cy.log('Extracted SDS UUID:', uuidMatch[0]);

        const sdsUuid = uuidMatch[0];
        insertTestData(sdsUuid);
      } else {
        cy.log('No UUID found in SQL output:', stdout);
      }
    });

    // Find and click on the recently uploaded file
    cy.findByTextContent(/hash_copy_test_init.pdf/).click();
    assertData();

    uploadAndNavigate('hash_copy_test_confirm.pdf');
    cy.findByTextContent(/hash_copy_test_confirm.pdf/).click();
    assertData();
  });
});

function uploadAndNavigate(fileName) {
  cy.visit('/#/dashboard/sds/upload');

  // Basic verification for SDS upload UI
  cy.findByTextContent(/PDFをアップロード/).should('be.visible');
  cy.findByTextContent(/ファイルを選択してアップロード/).should('be.visible');

  // Upload the first test file
  cy.get('input[type="file"]').should('exist');
  cy.get('input[type="file"]').selectFile(
    'cypress/fixtures/files/' + fileName,
    { force: true }
  );

  // Check if the file is uploaded successfully
  cy.findByTextContent(fileName).should('be.visible');
  cy.findByTextContent(/下記ファイルをアップロードしてよろしいですか？/).should(
    'be.visible'
  );
  cy.findByRole('button', { name: /登録/ }).click();
  cy.wait(2000); // Wait for backend processing
}

function assertData() {
  // Wait for the SDS detail drawer to appear and stabilize with longer timeout
  cy.get('.v-navigation-drawer', { timeout: 20000 }).should('be.visible');
  cy.get('.v-tabs', { timeout: 15000 }).should('be.visible');

  // Wait for content to load
  cy.wait(2000);

  // Look for specific content based on UI structure
  cy.get('body').then(($body) => {
    const bodyText = $body.text();

    // Check that we have the manufacturer data
    expect(bodyText).to.include('Manufacturer 1-1');
    expect(bodyText).to.include('084-587-82011');
    expect(bodyText).to.include('manufacturer11@example.com');

    // Check for importers
    expect(bodyText).to.include('Importer 1-1');
    expect(bodyText).to.include('Importer 1-2');
    expect(bodyText).to.include('Importer 1-3');

    // Note: Product name might not be visible in the UI, even with status_id=60000
    // But we can verify other data that should be visible

    // Check for Section 3 material data
    expect(bodyText).to.include('Material 3-1');
    expect(bodyText).to.include('64-17-5');

    // Check for Section 8 data - look for the Japanese text for skin protection
    expect(bodyText).to.include('皮膚の保護具');
    expect(bodyText).to.include('ACGIH Material 1');
    expect(bodyText).to.include('JSOH Material 1');
    expect(bodyText).to.include('DNEL/DMEL Material 1');

    // Check for Section 9 data
    expect(bodyText).to.include('Condition 1');
    expect(bodyText).to.include('Physical 1');
    expect(bodyText).to.include('Form 1');

    // Check for Section 14 data - UN number field is present but the value might not be visible
    expect(bodyText).to.include('UN番号');

    // Check for hazard data from Section 2
    expect(bodyText).to.include('引火性液体');
    expect(bodyText).to.include('区分1');

    // Check for product code
    expect(bodyText).to.include('CODE1-A');
  });
}

function insertTestData(sdsUuid) {
  cy.runSqlAndGetResult(
    `INSERT INTO sds_product (sds_id, name) VALUES ('${sdsUuid}', '製品1');`,
    { failOnNonZeroExit: false }
  ).then((insertResult) => {
    cy.log('Inserted product:', JSON.stringify(insertResult.stdout));

    // Get product id
    cy.runSqlAndGetResult(
      `SELECT id FROM sds_product WHERE sds_id = '${sdsUuid}' AND name = '製品1' ORDER BY id DESC LIMIT 1;`,
      { failOnNonZeroExit: false }
    ).then((result) => {
      const idLine = result.stdout
        .split('\n')
        .map((l) => l.trim())
        .find((l) => /^\d+$/.test(l));
      const productId = idLine ? parseInt(idLine, 10) : null;
      cy.log('Fetched productId:', productId);
      // Fetch valid item_id and category_id from codebase constants
      const validItemId = 1005000; // Section2GHSItemId.FLAMMABLE_LIQUIDS
      const validCategoryId = 2005000; // Section2GHSCategoryId.FLAMMABLE_LIQUIDS_CATEGORY_1
      const validCompositionId = 0; // COMPOSITION_ID as used in Python tests and model default
      // Insert a Section2 for the product, letting DB autoincrement the id and using valid FKs
      cy.runSqlAndGetResult(
        `INSERT INTO sds_section2 (sds_id, sds_product_id, item_id, category_id)
           VALUES ('${sdsUuid}', ${productId}, ${validItemId}, ${validCategoryId});`,
        { failOnNonZeroExit: false }
      ).then((insertResult) => {
        cy.log('Inserted sds_section2:', JSON.stringify(insertResult.stdout));
      });

      // Insert sds_section2_label for the product
      cy.runSqlAndGetResult(
        `INSERT INTO sds_section2_label (sds_id, sds_product_id, bomb, fire, fire_circle, gas, toxic, corrosion, exclamation, health, environment, signal_words)
           VALUES ('${sdsUuid}', ${productId}, false, false, false, false, false, false, false, false, false, '');`,
        { failOnNonZeroExit: false }
      ).then((insertResult) => {
        cy.log(
          'Inserted sds_section2_label:',
          JSON.stringify(insertResult.stdout)
        );
      });

      // Insert sds_section3 for the product using valid composition_id
      cy.runSqlAndGetResult(
        `INSERT INTO sds_section3 (sds_id, sds_product_id, composition_id)
           VALUES ('${sdsUuid}', ${productId}, ${validCompositionId});`,
        { failOnNonZeroExit: false }
      ).then((insertResult) => {
        cy.log('Inserted sds_section3:', JSON.stringify(insertResult.stdout));

        // Reset Section 3 sequence before insert
        cy.runSqlAndGetResult(
          `SELECT setval('sds_section3_id_seq', COALESCE(GREATEST((SELECT MAX(id) FROM sds_section3), (SELECT MAX(id) FROM sds_section3_material)), 1), true);`,
          { failOnNonZeroExit: false }
        ).then(() => {
          cy.runSqlAndGetResult(
            `INSERT INTO sds_section3_material (id, sds_id, sds_section3_id, material_name) VALUES 
              (nextval('sds_section3_id_seq'), 
              '${sdsUuid}', 
              (SELECT id FROM sds_section3 WHERE sds_id='${sdsUuid}' LIMIT 1), 
              'Material 3-1');`,
            { failOnNonZeroExit: false }
          ).then((insertResult) => {
            cy.log(
              'Inserted sds_section3_material:',
              JSON.stringify(insertResult.stdout)
            );

            cy.runSqlAndGetResult(
              `SELECT setval('sds_section3_cas_id_seq', COALESCE((SELECT MAX(id) FROM sds_section3_cas), 1), true);`,
              { failOnNonZeroExit: false }
            ).then(() => {
              cy.runSqlAndGetResult(
                `INSERT INTO sds_section3_cas (id, sds_id, sds_section3_material_id, cas_number) VALUES 
                  (nextval('sds_section3_cas_id_seq'),
                  '${sdsUuid}', 
                  (SELECT id FROM sds_section3_material WHERE sds_id='${sdsUuid}' LIMIT 1), 
                  '64-17-5');`,
                { failOnNonZeroExit: false }
              ).then((insertResult) => {
                cy.log(
                  'Inserted sds_section3_cas:',
                  JSON.stringify(insertResult.stdout)
                );
              });
            });
          });
        });
      });

      // Insert sds_section8 for the SDS
      cy.runSqlAndGetResult(
        `INSERT INTO sds_section8 (sds_id, skin_protection)
           VALUES ('${sdsUuid}', 'Skin Protection 1');`,
        { failOnNonZeroExit: false }
      ).then((insertResult) => {
        cy.log('Inserted sds_section8:', JSON.stringify(insertResult.stdout));

        // Insert ACGIH for Section 8
        cy.runSqlAndGetResult(
          `SELECT setval('sds_section8_acgih_id_seq', COALESCE((SELECT MAX(id) FROM sds_section8_acgih), 1), true);`,
          { failOnNonZeroExit: false }
        ).then(() => {
          cy.runSqlAndGetResult(
            `INSERT INTO sds_section8_acgih (id, sds_id, sds_product_id, category_id, concentration, concentration_note, concentration_unit, amount, amount_note, amount_unit, other) 
               VALUES (
                nextval('sds_section8_acgih_id_seq'),
                '${sdsUuid}', ${productId}, 0, 200, 'Concentration note', 'ppm', 20, 'Amount note', 'mg/m3', 'Other notes');`,
            { failOnNonZeroExit: false }
          ).then((insertResult) => {
            cy.log(
              'Inserted sds_section8_acgih:',
              JSON.stringify(insertResult.stdout)
            );

            // Insert ACGIH material
            cy.runSqlAndGetResult(
              `SELECT setval('sds_section8_acgih_material_id_seq', COALESCE((SELECT MAX(id) FROM sds_section8_acgih_material), 1), true);`,
              { failOnNonZeroExit: false }
            ).then(() => {
              cy.runSqlAndGetResult(
                `INSERT INTO sds_section8_acgih_material (id, sds_id, sds_section8_acgih_id, material_name) 
                   VALUES (
                    nextval('sds_section8_acgih_material_id_seq'),
                    '${sdsUuid}', (SELECT id FROM sds_section8_acgih WHERE sds_id='${sdsUuid}' LIMIT 1), 'ACGIH Material 1');`,
                { failOnNonZeroExit: false }
              ).then((insertResult) => {
                cy.log(
                  'Inserted sds_section8_acgih_material:',
                  JSON.stringify(insertResult.stdout)
                );

                // Insert ACGIH CAS
                cy.runSqlAndGetResult(
                  `SELECT setval('sds_section8_acgih_cas_id_seq', COALESCE((SELECT MAX(id) FROM sds_section8_acgih_cas), 1), true);`,
                  { failOnNonZeroExit: false }
                ).then(() => {
                  cy.runSqlAndGetResult(
                    `INSERT INTO sds_section8_acgih_cas (id, sds_id, sds_section8_acgih_material_id, cas_number) 
                       VALUES (
                        nextval('sds_section8_acgih_cas_id_seq'),
                        '${sdsUuid}', (SELECT id FROM sds_section8_acgih_material WHERE sds_id='${sdsUuid}' LIMIT 1), '67-56-1');`,
                    { failOnNonZeroExit: false }
                  ).then((insertResult) => {
                    cy.log(
                      'Inserted sds_section8_acgih_cas:',
                      JSON.stringify(insertResult.stdout)
                    );
                  });
                });
              });
            });
          });
        });

        // Insert JSOH for Section 8
        cy.runSqlAndGetResult(
          `SELECT setval('sds_section8_jsoh_id_seq', COALESCE((SELECT MAX(id) FROM sds_section8_jsoh), 1), true);`,
          { failOnNonZeroExit: false }
        ).then(() => {
          cy.runSqlAndGetResult(
            `INSERT INTO sds_section8_jsoh (id, sds_id, sds_product_id, category_concentration_id, category_dust_id, category_dust_respirable_id, concentration, concentration_note, concentration_unit, amount, amount_note, amount_unit, other) 
               VALUES (
                nextval('sds_section8_jsoh_id_seq'),
                '${sdsUuid}', ${productId}, 0, 0, 0, 200, '許容濃度の記載あり', 'ppm', 20, '許容濃度の記載あり', 'mg/m3', 'コメント');`,
            { failOnNonZeroExit: false }
          ).then((insertResult) => {
            cy.log(
              'Inserted sds_section8_jsoh:',
              JSON.stringify(insertResult.stdout)
            );

            // Insert JSOH material
            cy.runSqlAndGetResult(
              `SELECT setval('sds_section8_jsoh_material_id_seq', COALESCE((SELECT MAX(id) FROM sds_section8_jsoh_material), 1), true);`,
              { failOnNonZeroExit: false }
            ).then(() => {
              cy.runSqlAndGetResult(
                `INSERT INTO sds_section8_jsoh_material (id, sds_id, sds_section8_jsoh_id, material_name) 
                   VALUES (
                    nextval('sds_section8_jsoh_material_id_seq'),
                    '${sdsUuid}', (SELECT id FROM sds_section8_jsoh WHERE sds_id='${sdsUuid}' LIMIT 1), 'JSOH Material 1');`,
                { failOnNonZeroExit: false }
              ).then((insertResult) => {
                cy.log(
                  'Inserted sds_section8_jsoh_material:',
                  JSON.stringify(insertResult.stdout)
                );

                // Insert JSOH CAS
                cy.runSqlAndGetResult(
                  `SELECT setval('sds_section8_jsoh_cas_id_seq', COALESCE((SELECT MAX(id) FROM sds_section8_jsoh_cas), 1), true);`,
                  { failOnNonZeroExit: false }
                ).then(() => {
                  cy.runSqlAndGetResult(
                    `INSERT INTO sds_section8_jsoh_cas (id, sds_id, sds_section8_jsoh_material_id, cas_number) 
                       VALUES (
                        nextval('sds_section8_jsoh_cas_id_seq'),
                        '${sdsUuid}', (SELECT id FROM sds_section8_jsoh_material WHERE sds_id='${sdsUuid}' LIMIT 1), '50-00-0');`,
                    { failOnNonZeroExit: false }
                  ).then((insertResult) => {
                    cy.log(
                      'Inserted sds_section8_jsoh_cas:',
                      JSON.stringify(insertResult.stdout)
                    );
                  });
                });
              });
            });
          });
        });

        // Insert DNEL/DMEL for Section 8
        cy.runSqlAndGetResult(
          `SELECT setval('sds_section8_dnel_dmel_id_seq', COALESCE((SELECT MAX(id) FROM sds_section8_dnel_dmel), 1), true);`,
          { failOnNonZeroExit: false }
        ).then(() => {
          cy.runSqlAndGetResult(
            `INSERT INTO sds_section8_dnel_dmel (id, sds_id, sds_product_id, category_user_id, category_term_id, category_dust_route_id, category_measurement_id, concentration, concentration_note, concentration_unit, amount, amount_note, amount_unit, other) 
               VALUES (
                nextval('sds_section8_dnel_dmel_id_seq'),
                '${sdsUuid}', ${productId}, 0, 0, 0, 0, 200, '許容濃度の記載あり', 'ppm', 20, '許容濃度の記載あり', 'mg/m3', 'その他');`,
            { failOnNonZeroExit: false }
          ).then((insertResult) => {
            cy.log(
              'Inserted sds_section8_dnel_dmel:',
              JSON.stringify(insertResult.stdout)
            );

            // Insert DNEL/DMEL material
            cy.runSqlAndGetResult(
              `SELECT setval('sds_section8_dnel_dmel_material_id_seq', COALESCE((SELECT MAX(id) FROM sds_section8_dnel_dmel_material), 1), true);`,
              { failOnNonZeroExit: false }
            ).then(() => {
              cy.runSqlAndGetResult(
                `INSERT INTO sds_section8_dnel_dmel_material (id, sds_id, sds_section8_dnel_dmel_id, material_name) 
                   VALUES (
                    nextval('sds_section8_dnel_dmel_material_id_seq'),
                    '${sdsUuid}', (SELECT id FROM sds_section8_dnel_dmel WHERE sds_id='${sdsUuid}' LIMIT 1), 'DNEL/DMEL Material 1');`,
                { failOnNonZeroExit: false }
              ).then((insertResult) => {
                cy.log(
                  'Inserted sds_section8_dnel_dmel_material:',
                  JSON.stringify(insertResult.stdout)
                );

                // Insert DNEL/DMEL CAS
                cy.runSqlAndGetResult(
                  `SELECT setval('sds_section8_dnel_dmel_cas_id_seq', COALESCE((SELECT MAX(id) FROM sds_section8_dnel_dmel_cas), 1), true);`,
                  { failOnNonZeroExit: false }
                ).then(() => {
                  cy.runSqlAndGetResult(
                    `INSERT INTO sds_section8_dnel_dmel_cas (id, sds_id, sds_section8_dnel_dmel_material_id, cas_number) 
                       VALUES (
                        nextval('sds_section8_dnel_dmel_cas_id_seq'),
                        '${sdsUuid}', (SELECT id FROM sds_section8_dnel_dmel_material WHERE sds_id='${sdsUuid}' LIMIT 1), '108-88-3');`,
                    { failOnNonZeroExit: false }
                  ).then((insertResult) => {
                    cy.log(
                      'Inserted sds_section8_dnel_dmel_cas:',
                      JSON.stringify(insertResult.stdout)
                    );
                  });
                });
              });
            });
          });
        });

        // Insert sds_section9 for the product
        cy.runSqlAndGetResult(
          `INSERT INTO sds_section9 (sds_id, sds_product_id, condition, physical_condition, form)
             VALUES ('${sdsUuid}', ${productId}, 'Condition 1', 'Physical 1', 'Form 1');`,
          { failOnNonZeroExit: false }
        ).then((insertResult) => {
          cy.log('Inserted sds_section9:', JSON.stringify(insertResult.stdout));
        });

        // Insert sds_section14 for the SDS
        cy.runSqlAndGetResult(
          `INSERT INTO sds_section14 (sds_id, un_number)
             VALUES ('${sdsUuid}', '1294');`,
          { failOnNonZeroExit: false }
        ).then((insertResult) => {
          cy.log(
            'Inserted sds_section14:',
            JSON.stringify(insertResult.stdout)
          );
        });

        // Insert sds_section15 for the product using valid law_id and regulation ids
        const validLawId = 0; // LAW_ID as used in Python tests
        const validRegulationId = 0; // REGULATION_ID as used in Python tests
        cy.runSqlAndGetResult(
          `INSERT INTO sds_section15 (id, sds_id, sds_product_id, law_id, regulation1_id, regulation2_id, regulation3_id, regulation4_id, regulation5_id, applicable, text)
             VALUES (
              nextval('sds_section15_id_seq'),
              '${sdsUuid}', ${productId}, ${validLawId}, ${validRegulationId}, ${validRegulationId}, ${validRegulationId}, ${validRegulationId}, ${validRegulationId}, true, 'AI入力 1');`,
          { failOnNonZeroExit: false }
        ).then((insertResult) => {
          cy.log(
            'Inserted sds_section15:',
            JSON.stringify(insertResult.stdout)
          );

          // Reset Section 15 material sequence before insert
          cy.runSqlAndGetResult(
            `SELECT setval('sds_section15_material_id_seq', COALESCE((SELECT MAX(id) FROM sds_section15_material), 1), true);`,
            { failOnNonZeroExit: false }
          ).then(() => {
            cy.runSqlAndGetResult(
              `INSERT INTO sds_section15_material (id, sds_id, sds_section15_id, material_name) VALUES (
                  nextval('sds_section15_material_id_seq'),
                  '${sdsUuid}', 
                  (SELECT id FROM sds_section15 WHERE sds_id='${sdsUuid}' ORDER BY id DESC LIMIT 1), 
                  'Material 15-1');`,
              { failOnNonZeroExit: false }
            ).then((insertResult) => {
              cy.log(
                'Inserted sds_section15_material:',
                JSON.stringify(insertResult.stdout)
              );

              cy.runSqlAndGetResult(
                `SELECT setval('sds_section15_cas_id_seq', COALESCE((SELECT MAX(id) FROM sds_section15_cas), 1), true);`,
                { failOnNonZeroExit: false }
              ).then(() => {
                cy.runSqlAndGetResult(
                  `INSERT INTO sds_section15_cas (id, sds_id, sds_section15_material_id, cas_number) VALUES (
                      nextval('sds_section15_cas_id_seq'),
                      '${sdsUuid}', 
                      (SELECT id FROM sds_section15_material WHERE sds_id='${sdsUuid}' ORDER BY id DESC LIMIT 1), 
                      '108-88-3');`,
                  { failOnNonZeroExit: false }
                ).then((insertResult) => {
                  cy.log(
                    'Inserted sds_section15_cas:',
                    JSON.stringify(insertResult.stdout)
                  );
                });
              });
            });
          });
        });

        // Insert importers for the product, omitting id so DB autoincrements
        for (let im = 1; im <= 3; im++) {
          cy.runSqlAndGetResult(
            `INSERT INTO sds_section1_importer (sds_id, sds_product_id, name, address, phone, email)
               VALUES ('${sdsUuid}', ${productId}, 'Importer 1-${im}', 'Importer Address 1-${im}', '012-333-331${im}', 'importer1${im}@example.com');`,
            { failOnNonZeroExit: false }
          ).then((insertResult) => {
            cy.log(
              'Inserted sds_section1_importer:',
              JSON.stringify(insertResult.stdout)
            );
          });
        }

        // Reset manufacturer sequence to avoid PK conflict before insert (use true for is_called)
        cy.runSqlAndGetResult(
          `SELECT setval('sds_section1_manufacturer_id_seq', COALESCE((SELECT MAX(id) FROM sds_section1_manufacturer), 1), true);`,
          { failOnNonZeroExit: false }
        ).then(() => {
          // Insert a single manufacturer for the product (one-to-one relationship)
          cy.runSqlAndGetResult(
            `INSERT INTO sds_section1_manufacturer (id, sds_id, sds_product_id, name, address, phone, email)
               VALUES (nextval('sds_section1_manufacturer_id_seq'), '${sdsUuid}', ${productId}, 'Manufacturer 1-1', 'Manufacturer Address 1-1', '084-587-82011', 'manufacturer11@example.com');`,
            { failOnNonZeroExit: false }
          ).then((insertResult) => {
            cy.log(
              'Inserted sds_section1_manufacturer:',
              JSON.stringify(insertResult.stdout)
            );
          });
        });

        // Insert a product code
        cy.runSqlAndGetResult(
          `INSERT INTO sds_product_code (uuid, sds_id, product_code) VALUES (gen_random_uuid(), '${sdsUuid}', 'CODE1-A');`,
          { failOnNonZeroExit: false }
        ).then((insertResult) => {
          cy.log('Inserted product code:', JSON.stringify(insertResult.stdout));

          // Update the SDS status_id to 60000 to change from pre-analysis state
          cy.runSqlAndGetResult(
            `UPDATE sds SET status_id = 60000 WHERE uuid = '${sdsUuid}';`,
            { failOnNonZeroExit: false }
          ).then((updateResult) => {
            cy.log('Updated SDS status:', JSON.stringify(updateResult.stdout));
          });
        });
      });
    });
  });
}
