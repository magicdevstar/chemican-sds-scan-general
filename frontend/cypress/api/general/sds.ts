import {
    SdsProduct,
    SdsSection1Importer,
    SdsSection1Manufacturer,
    SdsSection2GhsReproductiveToxicity,
    SdsSection2GhsToxicitySingleExposure,
    SdsSection2GhsToxicityRepeatedExposure,
    SdsSection3Material,
    SdsSection3Cas,
    SdsSection8ACGIH,
    SdsSection8ACGIHMaterial,
    SdsSection8ACGIHCas,
    SdsSection8JSOH,
    SdsSection8JSOHCas,
    SdsSection8JSOHMaterial,
    SdsSection8DNELDMEL,
    SdsSection8DNELDMELCas,
    SdsSection8DNELDMELMaterial,
    SdsSection9,
    SdsSection9BoilingPoint,
    SdsSection9FlashPoint,
    SdsSection15,
    SdsSection15Material,
    SdsSection15Cas,
    Sds,
} from '../../../src/interfaces/model/general/sds';
const companyId = '8df7241c-b66d-8b4c-2b2d-7fd775e8aff9';
const userId = '32713b58-df4d-27d9-4c28-cc659da6b133';
const sdsId = '153090f3-ae43-743d-8041-155386b22209';
const createdAt = '2023-06-14T10:32:14.129204';
const updatedAt = '2023-06-14T22:20:45.273679';
const publishedAt = '2023-06-14T22:20:45.273679';
const revisedAt = '2023-06-14T22:20:45.273679';

const products: Array<SdsProduct> = []
for (let i = 1; i < 6; i++) {
    const productId = i;
    const section1ImporterList: Array<SdsSection1Importer> = [];
    const sdsSection1ManufacturerList: Array<SdsSection1Manufacturer> = [];
    const sdsSection2GhsReproductiveToxicityList: Array<SdsSection2GhsReproductiveToxicity> = [];
    const sdsSection2GhsToxicityRepeatedExposureList: Array<SdsSection2GhsToxicityRepeatedExposure> = [];
    const sdsSection2GhsToxicitySingleExposureList: Array<SdsSection2GhsToxicitySingleExposure> = [];
    const sdsSection8ACGIHList: Array<SdsSection8ACGIH> = [];
    const sdsSection8JSOHList: Array<SdsSection8JSOH> = [];
    const sdsSection8DNELDMELList: Array<SdsSection8DNELDMEL> = [];
    const sdsSection9List: Array<SdsSection9> = [];
    const sdsSection15List: Array<SdsSection15> = [];
    const sdsSection3MaterialList: Array<SdsSection3Material> = [];

    for (let j = 1; j < 6; j++) {
        const sectionId = 10 * i + j;
        const sdsSection8ACGIHMaterialList: Array<SdsSection8ACGIHMaterial> = [];
        const sdsSection8JSOHMaterialList: Array<SdsSection8JSOHMaterial> = [];
        const sdsSection8DNELDMELMaterialList: Array<SdsSection8DNELDMELMaterial> = [];
        const sdsSection15MateialList: Array<SdsSection15Material> = [];
        const sdsSection15CasList: Array<SdsSection15Cas> = [];
        const sdsSection3CasList: Array<SdsSection3Cas> = [];
        const sdsSection8ACGIHCasList: Array<SdsSection8ACGIHCas> = [];
        const sdsSection8JSOHCasList: Array<SdsSection8JSOHCas> = [];
        const sdsSection8DNELDMELCasList: Array<SdsSection8DNELDMELCas> = [];
        const sdsSection9BoilingPointList: Array<SdsSection9BoilingPoint> = [];
        const sdsSection9FlashPointList: Array<SdsSection9FlashPoint> = [];
        for (let k = 1; k < 6; k++) {
            const sectionChildId = 100 * i + 10 * j + k;
            sdsSection3CasList.push({
                id: sectionChildId,
                sds_id: sdsId,
                sds_section3_material_id: sectionChildId,
                cas_number: `${String(sectionChildId)}`,
                created_at: createdAt,
                updated_at: updatedAt,
                deleted_at: null,
            });
            sdsSection8ACGIHCasList.push({
                id: sectionChildId,
                sds_id: sdsId,
                sds_section8_acgih_material_id: sectionChildId,
                cas_number: `${String(sectionChildId)}`,
                created_at: createdAt,
                updated_at: updatedAt,
                deleted_at: null,
            });
            sdsSection8JSOHCasList.push({
                id: sectionChildId,
                sds_id: sdsId,
                sds_section8_jsoh_material_id: sectionChildId,
                cas_number: `${String(sectionChildId)}`,
                created_at: createdAt,
                updated_at: updatedAt,
                deleted_at: null,
            });
            sdsSection8DNELDMELCasList.push({
                id: sectionChildId,
                sds_id: sdsId,
                sds_section8_dnel_dmel_material_id: sectionChildId,
                cas_number: `${String(sectionChildId)}`,
                created_at: createdAt,
                updated_at: updatedAt,
                deleted_at: null,
            });
            sdsSection15CasList.push({
                id: sectionChildId,
                sds_id: sdsId,
                sds_section15_material_id: sectionId,
                cas_number: `${String(sectionChildId)}`,
                created_at: createdAt,
                updated_at: updatedAt,
                deleted_at: null,
            });
            sdsSection9BoilingPointList.push({
                id: sectionChildId,
                sds_id: sdsId,
                sds_section9_id: sectionId,
                boiling_point_min: sectionChildId,
                boiling_point_max: sectionChildId,
                boiling_point_inequarity_sign_min: `${String(sectionChildId)}`,
                boiling_point_inequarity_sign_max: `${String(sectionChildId)}`,
                boiling_point_unit: `${String(sectionChildId)}`,
                boiling_point: `${String(sectionChildId)}`,
                measurement_method: `${String(sectionChildId)}`,
                note: `${String(sectionChildId)}`,
                created_at: createdAt,
                updated_at: updatedAt,
                deleted_at: null,
            });
            sdsSection9FlashPointList.push({
                id: sectionChildId,
                sds_id: sdsId,
                sds_section9_id: sectionId,
                flash_point_min: sectionChildId,
                flash_point_max: sectionChildId,
                flash_point_inequarity_sign_min: `${String(sectionChildId)}`,
                flash_point_inequarity_sign_max: `${String(sectionChildId)}`,
                flash_point_unit: `${String(sectionChildId)}`,
                flash_point: `${String(sectionChildId)}`,
                measurement_method: `${String(sectionChildId)}`,
                note: `${String(sectionChildId)}`,
                created_at: createdAt,
                updated_at: updatedAt,
                deleted_at: null,
            });

        }
        sdsSection3MaterialList.push({
            id: sectionId,
            sds_id: sdsId,
            sds_section3_id: sectionId,
            material_name: `${String(sectionId)}`,
            concentration_min: sectionId,
            concentration_max: sectionId,
            concentration_inequarity_sign_min: `${String(sectionId)}`,
            concentration_inequarity_sign_max: `${String(sectionId)}`,
            concentration_unit: `${String(sectionId)}`,
            concentration: `${String(sectionId)}`,
            encs_number: `${String(sectionId)}`,
            ishl_number: `${String(sectionId)}`,
            created_at: createdAt,
            updated_at: updatedAt,
            deleted_at: null,
            cas_list: sdsSection3CasList,
        });
        sdsSection8ACGIHMaterialList.push({
            id: sectionId,
            sds_id: sdsId,
            sds_section8_acgih_id: sectionId,
            material_name: `${String(sectionId)}`,
            cas_list: sdsSection8ACGIHCasList,
            created_at: createdAt,
            updated_at: updatedAt,
            deleted_at: null,
        });
        sdsSection8JSOHMaterialList.push({
            id: sectionId,
            sds_id: sdsId,
            sds_section8_jsoh_id: sectionId,
            material_name: `${String(sectionId)}`,
            cas_list: sdsSection8JSOHCasList,
            created_at: createdAt,
            updated_at: updatedAt,
            deleted_at: null,
        });
        sdsSection8DNELDMELMaterialList.push({
            id: sectionId,
            sds_id: sdsId,
            sds_section8_dnel_dmel_id: sectionId,
            material_name: `${String(sectionId)}`,
            cas_list: sdsSection8DNELDMELCasList,
            created_at: createdAt,
            updated_at: updatedAt,
            deleted_at: null,
        });
        sdsSection15MateialList.push({
            id: sectionId,
            sds_id: sdsId,
            sds_section15_id: sectionId,
            material_name: `${String(sectionId)}`,
            cas_list: sdsSection15CasList,
            created_at: createdAt,
            updated_at: updatedAt,
            deleted_at: null,
        });
        section1ImporterList.push({
            id: sectionId,
            sds_id: sdsId,
            sds_product_id: productId,
            name: `${String(sectionId)}`,
            address: `${String(sectionId)}`,
            phone: `${String(sectionId)}`,
            email: `${String(sectionId)}`,
            created_at: createdAt,
            updated_at: updatedAt,
            deleted_at: null
        })
        sdsSection1ManufacturerList.push({
            id: sectionId,
            sds_id: sdsId,
            sds_product_id: productId,
            name: `${String(sectionId)}`,
            address: `${String(sectionId)}`,
            phone: `${String(sectionId)}`,
            email: `${String(sectionId)}`,
            created_at: createdAt,
            updated_at: updatedAt,
            deleted_at: null
        })
        sdsSection2GhsReproductiveToxicityList.push({
            id: sectionId,
            sds_id: sdsId,
            sds_product_id: productId,
            text: `${String(sectionId)}`,
            created_at: createdAt,
            updated_at: updatedAt,
            deleted_at: null
        })
        sdsSection2GhsToxicityRepeatedExposureList.push({
            id: sectionId,
            sds_id: sdsId,
            sds_product_id: productId,
            text: `${String(sectionId)}`,
            created_at: createdAt,
            updated_at: updatedAt,
            deleted_at: null
        })
        sdsSection2GhsToxicitySingleExposureList.push({
            id: sectionId,
            sds_id: sdsId,
            sds_product_id: productId,
            text: `${String(sectionId)}`,
            created_at: createdAt,
            updated_at: updatedAt,
            deleted_at: null
        })
        sdsSection8ACGIHList.push({
            id: sectionId,
            sds_id: sdsId,
            sds_product_id: productId,
            category: `${String(sectionId)}`,
            concentration_note: `${String(sectionId)}`,
            amount: sectionId,
            amount_unit: `${String(sectionId)}`,
            amount_note: `${String(sectionId)}`,
            concentration: sectionId,
            concentration_unit: `${String(sectionId)}`,
            other: `${String(sectionId)}`,
            created_at: createdAt,
            updated_at: updatedAt,
            deleted_at: null,
            material_list: sdsSection8ACGIHMaterialList,
        })
        sdsSection8JSOHList.push({
            id: sectionId,
            sds_id: sdsId,
            sds_product_id: productId,
            category_dust: `${String(sectionId)}`,
            category_dust_respirable: `${String(sectionId)}`,
            category_concentration: `${String(sectionId)}`,
            concentration_note: `${String(sectionId)}`,
            amount: sectionId,
            amount_unit: `${String(sectionId)}`,
            amount_note: `${String(sectionId)}`,
            concentration: sectionId,
            concentration_unit: `${String(sectionId)}`,
            other: `${String(sectionId)}`,
            created_at: createdAt,
            updated_at: updatedAt,
            deleted_at: null,
            material_list: sdsSection8JSOHMaterialList,
        })
        sdsSection8DNELDMELList.push({
            id: sectionId,
            sds_id: sdsId,
            sds_product_id: productId,
            category_user: `${String(sectionId)}`,
            category_term: `${String(sectionId)}`,
            category_dust_route: `${String(sectionId)}`,
            category_measurement: `${String(sectionId)}`,
            concentration_note: `${String(sectionId)}`,
            amount: sectionId,
            amount_unit: `${String(sectionId)}`,
            amount_note: `${String(sectionId)}`,
            concentration: sectionId,
            concentration_unit: `${String(sectionId)}`,
            other: `${String(sectionId)}`,
            created_at: createdAt,
            updated_at: updatedAt,
            deleted_at: null,
            material_list: sdsSection8DNELDMELMaterialList,
        })
        sdsSection9List.push({
            id: sectionId,
            sds_id: sdsId,
            sds_product_id: productId,
            condition: `${String(sectionId)}`,
            form: `${String(sectionId)}`,
            physical_condition: `${String(sectionId)}`,
            flash_point: `${String(sectionId)}`,
            measurement_method: `${String(sectionId)}`,
            created_at: createdAt,
            updated_at: updatedAt,
            deleted_at: null,
            boiling_point_list: sdsSection9BoilingPointList,
            flash_point_list: sdsSection9FlashPointList,
        });
        sdsSection15List.push({
            id: sectionId,
            sds_id: sdsId,
            sds_product_id: productId,
            law: `${String(sectionId)}`,
            regulation1: `${String(sectionId)}`,
            regulation2: `${String(sectionId)}`,
            regulation3: `${String(sectionId)}`,
            regulation4: `${String(sectionId)}`,
            regulation5: `${String(sectionId)}`,
            applicable: j % 2 === 0,
            created_at: createdAt,
            updated_at: updatedAt,
            deleted_at: null,
            material_list: sdsSection15MateialList,
        });
    }
    products.push({
        id: productId,
        sds_id: sdsId,
        name: `${String(productId)}`,
        created_at: createdAt,
        updated_at: updatedAt,
        deleted_at: null,
        sds_section1_importers: section1ImporterList,
        sds_section1_manufacturers: sdsSection1ManufacturerList,
        sds_section2_ghs_reproductive_toxicities: sdsSection2GhsReproductiveToxicityList,
        sds_section2_ghs_toxicity_repeated_exposures: sdsSection2GhsToxicityRepeatedExposureList,
        sds_section2_ghs_toxicity_single_exposures: sdsSection2GhsToxicitySingleExposureList,
        sds_section8_acgih_list: sdsSection8ACGIHList,
        sds_section8_jsoh_list: sdsSection8JSOHList,
        sds_section8_dnel_dmel_list: sdsSection8DNELDMELList,
        sds_section9_list: sdsSection9List,
        sds_section15_list: sdsSection15List,
        sds_section2_ghs: {
            id: productId,
            sds_id: sdsId,
            sds_product_id: productId,
            gases_under_pressure: String(productId),
            oxidizing_liquids: String(productId),
            acute_toxicity_inhalation_gases: String(productId),
            skin_sensitization: String(productId),
            flammable_liquids: String(productId),
            oxidizing_solids: String(productId),
            acute_toxicity_inhalation_vapours: String(productId),
            germ_cell_mutagenicity: String(productId),
            flammable_solids: String(productId),
            organic_peroxides: String(productId),
            acute_toxicity_inhalation_dusts: String(productId),
            carcinogenicity: String(productId),
            explosives: String(productId),
            self_reactive: String(productId),
            corrosive_to_metals: String(productId),
            aspiration_hazard: String(productId),
            hazardous_to_the_aquatic_environment_acute: String(productId),
            flammable_gases: String(productId),
            pyrophoric_liquids: String(productId),
            desensitized_explosives: String(productId),
            acute_toxicity_inhalation_mists: String(productId),
            hazardous_to_the_aquatic_environment_long_term: String(productId),
            aerosols: String(productId),
            pyrophoric_solids: String(productId),
            acute_toxicity_oral: String(productId),
            skin_corrosion_irritation: String(productId),
            hazardous_to_the_ozone_layer: String(productId),
            oxidizing_gases: String(productId),
            self_heating: String(productId),
            acute_toxicity_dermal: String(productId),
            serious_eye_damage_irritation: String(productId),
            substances_and_mixtures: String(productId),
            respiratory_sensitization: String(productId),
            created_at: String(productId),
            updated_at: updatedAt,
            deleted_at: String(productId),
        },
        sds_section2_label: {
            id: productId,
            sds_id: sdsId,
            sds_product_id: productId,
            fire: true,
            gas: true,
            toxic: true,
            exclamation: true,
            environment: true,
            bomb: true,
            fire_circle: true,
            corrosion: true,
            health: true,
            signal_words: String(productId),
            created_at: createdAt,
            updated_at: updatedAt,
            deleted_at: null,
        },
        sds_section3: {
            id: productId,
            sds_id: sdsId,
            sds_product_id: productId,
            composition: "なし",
            created_at: createdAt,
            updated_at: updatedAt,
            deleted_at: null,
            material_list: sdsSection3MaterialList,
        },
    });
};

export const response: Sds = {
    id: 1,
    uuid: sdsId,
    name: "sds.pdf",
    replaced_name: "sds.pdf",
    timestamp: 1685961871,
    status_id: 30000,
    company_id: companyId,
    updated_by: userId,
    note: "",
    published_at: publishedAt,
    revised_at: revisedAt,
    created_at: createdAt,
    updated_at: updatedAt,
    deleted_at: null,
    sds_products: products,
    sds_section8_list: [
        {
            id: 1,
            sds_id: sdsId,
            skin_protection: "1",
            created_at: createdAt,
            updated_at: updatedAt,
            deleted_at: null,
        }
    ],
    sds_section14: {
        id: 1,
        sds_id: sdsId,
        un_number: "1",
        created_at: createdAt,
        updated_at: updatedAt,
        deleted_at: null,
    },
};

export const sampleResponse = {
    "id": 4359,
    "published_at": "2023-09-14",
    "company_id": "3b4783df-262b-4f7e-9444-8064962cfd90",
    "revised_at": "2023-09-20",
    "name": "realdata.pdf",
    "replaced_name": "realdata.pdf",
    "created_at": "2023-06-23T23:19:08.081621",
    "timestamp": 1687529952,
    "updated_at": "2023-09-06T14:17:59.539939",
    "updated_by": "1b98e187-00e2-4c95-977e-bffe577e9c46",
    "deleted_at": null,
    "status_id": 30000,
    "uuid": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
    "note": "備考欄",
    "sds_products": [
      {
        "id": 6634,
        "name": "TEST_00000",
        "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
        "created_at": "2023-09-06T14:17:59.539939",
        "updated_at": "2023-09-06T14:20:55.117878",
        "deleted_at": null,
        "sds": null,
        "sds_section1_manufacturers": [
          {
            "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
            "name": "株式会社TEST化学",
            "phone": "03-1111-1111|03-2222-2222",
            "created_at": "2023-09-06T14:17:59.539939",
            "deleted_at": null,
            "sds_product_id": 6634,
            "id": 6392,
            "address": "東京都千代田区1-1-1",
            "email": "test@test.com",
            "updated_at": "2023-09-06T14:20:55.117878",
            "sds": [],
            "sds_product": null
          }
        ],
        "sds_section1_importers": [
          {
            "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
            "sds_product_id": 6634,
            "address": "Thailand",
            "email": "importer@importer.com",
            "updated_at": "2023-09-06T14:20:55.117878",
            "id": 6137,
            "name": "Importer Inc.",
            "phone": "092-1111-1111|092-2222-2222",
            "created_at": "2023-09-06T14:17:59.539939",
            "deleted_at": null,
            "sds": [],
            "sds_product": null
          }
        ],
        "sds_section2_label": {
          "id": 18124,
          "sds_product_id": 6634,
          "fire": false,
          "gas": false,
          "toxic": false,
          "exclamation": true,
          "environment": true,
          "created_at": "2023-09-06T14:17:59.539939",
          "deleted_at": null,
          "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
          "bomb": true,
          "fire_circle": true,
          "corrosion": false,
          "health": false,
          "signal_words": "警告 ; Warning",
          "updated_at": "2023-09-06T14:20:55.117878"
        },
        "sds_section2_ghs": {
          "id": 9614,
          "gases_under_pressure": "圧縮ガス ; Compressed gas|液化ガス ; Liquefied gas",
          "oxidizing_liquids": "区分1 ; Category1",
          "acute_toxicity_inhalation_gases": "区分1 ; Category1",
          "skin_sensitization": "区分1 ; Category1",
          "updated_at": "2023-09-06T14:20:55.117878",
          "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
          "flammable_liquids": "区分1 ; Category1",
          "oxidizing_solids": "区分1 ; Category1",
          "acute_toxicity_inhalation_vapours": "区分1 ; Category1",
          "germ_cell_mutagenicity": "区分1 ; Category1",
          "deleted_at": null,
          "sds_product_id": 6634,
          "flammable_solids": "区分1 ; Category1",
          "organic_peroxides": "タイプ A ; TypeA",
          "acute_toxicity_inhalation_dusts": "区分1 ; Category1",
          "carcinogenicity": "区分1 ; Category1",
          "explosives": "等級 1.1 ; Division 1.1",
          "self_reactive": "タイプ A ; TypeA",
          "corrosive_to_metals": "区分1 ; Category1",
          "aspiration_hazard": "区分1 ; Category1",
          "hazardous_to_the_aquatic_environment_acute": "区分1 ; Category1",
          "flammable_gases": "区分1 ; Category1",
          "pyrophoric_liquids": "区分1 ; Category1",
          "desensitized_explosives": "区分1 ; Category1",
          "acute_toxicity_inhalation_mists": "区分1 ; Category1",
          "hazardous_to_the_aquatic_environment_long_term": "区分1 ; Category1",
          "aerosols": "区分1 ; Category1",
          "pyrophoric_solids": "区分1 ; Category1",
          "acute_toxicity_oral": "区分1 ; Category1",
          "skin_corrosion_irritation": "区分1 ; Category1",
          "hazardous_to_the_ozone_layer": "区分1 ; Category1",
          "oxidizing_gases": "区分1 ; Category1",
          "self_heating": "区分1 ; Category1",
          "acute_toxicity_dermal": "区分1 ; Category1",
          "serious_eye_damage_irritation": "区分1 ; Category1",
          "created_at": "2023-09-06T14:17:59.539939",
          "substances_and_mixtures": "区分1 ; Category1",
          "respiratory_sensitization": "区分1 ; Category1"
        },
        "sds_section2_ghs_reproductive_toxicities": [
          {
            "id": 891,
            "sds_product_id": 6634,
            "created_at": "2023-09-06T14:17:59.539939",
            "deleted_at": null,
            "text": "区分1 ; Category1(授乳に対するまたは授乳を介した影響 ; Effects on or Through Lactation)",
            "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
            "updated_at": "2023-09-06T14:20:55.117878"
          },
          {
            "id": 892,
            "sds_product_id": 6634,
            "created_at": "2023-09-06T14:17:59.539939",
            "deleted_at": null,
            "text": "区分1A ; Category1A(奇形 ; Malformations)",
            "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
            "updated_at": "2023-09-06T14:20:55.117878"
          }
        ],
        "sds_section2_ghs_toxicity_single_exposures": [
          {
            "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
            "text": "区分1 ; Category1(呼吸器 ; Respiratory Tract|呼吸器系 ; Respiratory System|肺 ; Lung)",
            "updated_at": "2023-09-06T14:20:55.117878",
            "deleted_at": null,
            "id": 660,
            "sds_product_id": 6634,
            "created_at": "2023-09-06T14:17:59.539939"
          },
          {
            "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
            "text": "区分2 ; Category2(血液凝固系 ; Blood Coagulation System|自律神経系 ; Autonomic Nervous System|聴覚器 ; Auditory System)",
            "updated_at": "2023-09-06T14:20:55.117878",
            "deleted_at": null,
            "id": 661,
            "sds_product_id": 6634,
            "created_at": "2023-09-06T14:17:59.539939"
          },
          {
            "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
            "text": "区分3 ; Category3(麻酔効果 ; Anesthetic Effect)",
            "updated_at": "2023-09-06T14:20:55.117878",
            "deleted_at": null,
            "id": 662,
            "sds_product_id": 6634,
            "created_at": "2023-09-06T14:17:59.539939"
          }
        ],
        "sds_section2_ghs_toxicity_repeated_exposures": [
          {
            "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
            "text": "区分1 ; Category1(呼吸器 ; Respiratory Tract|呼吸器系 ; Respiratory System|肺 ; Lung)",
            "updated_at": "2023-09-06T14:20:55.117878",
            "sds_product_id": 6634,
            "id": 580,
            "created_at": "2023-09-06T14:17:59.539939",
            "deleted_at": null
          }
        ],
        "sds_section3": {
          "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
          "composition": "単一製品・化学物質 ; Substance",
          "updated_at": "2023-09-06T14:20:55.117878",
          "sds_product_id": 6634,
          "id": 126,
          "created_at": "2023-09-06T14:17:59.539939",
          "deleted_at": null,
          "sds_product": null,
          "material_list": [
            {
              "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
              "material_name": "エタン",
              "encs_number": "-",
              "concentration_inequarity_sign_min": "≧",
              "concentration_unit": "%",
              "concentration_max": 50,
              "created_at": "2023-09-06T14:20:55.117878",
              "deleted_at": null,
              "sds_section3_id": 126,
              "id": 7152,
              "concentration": "",
              "ishl_number": "-",
              "concentration_inequarity_sign_max": "≦",
              "concentration_min": 25,
              "updated_at": "2023-09-06T14:20:55.117878",
              "sds_section3": null,
              "cas_list": [
                {
                  "cas_number": "1111-1111",
                  "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
                  "created_at": "2023-09-06T14:20:55.117878",
                  "deleted_at": null,
                  "id": 10187,
                  "sds_section3_material_id": 7152,
                  "updated_at": "2023-09-06T14:20:55.117878",
                  "sds_section3_material": null
                }
              ]
            },
            {
              "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
              "material_name": "メタン",
              "encs_number": "-",
              "concentration_inequarity_sign_min": ">",
              "concentration_unit": "%",
              "concentration_max": 100,
              "created_at": "2023-09-06T14:20:55.117878",
              "deleted_at": null,
              "sds_section3_id": 126,
              "id": 7153,
              "concentration": "",
              "ishl_number": "-",
              "concentration_inequarity_sign_max": "≦",
              "concentration_min": 50,
              "updated_at": "2023-09-06T14:20:55.117878",
              "sds_section3": null,
              "cas_list": [
                {
                  "cas_number": "2222-2222",
                  "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
                  "created_at": "2023-09-06T14:20:55.117878",
                  "deleted_at": null,
                  "id": 10188,
                  "sds_section3_material_id": 7153,
                  "updated_at": "2023-09-06T14:20:55.117878",
                  "sds_section3_material": null
                }
              ]
            }
          ]
        },
        "sds_section8_jsoh_list": [
          {
            "category_dust": "第1種粉塵 ; Class1",
            "amount_unit": "",
            "category_dust_respirable": "総粉じん ; Total",
            "other": "test",
            "concentration": null,
            "created_at": "2023-09-06T14:20:55.117878",
            "concentration_note": "",
            "updated_at": "2023-09-06T14:20:55.117878",
            "id": 3806,
            "concentration_unit": "",
            "deleted_at": null,
            "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
            "amount": 25,
            "sds_product_id": 6634,
            "amount_note": "",
            "category_concentration": "",
            "sds": null,
            "sds_product": null,
            "material_list": [
              {
                "sds_section8_jsoh_id": 3806,
                "id": 1762,
                "material_name": "エタン",
                "updated_at": "2023-09-06T14:20:55.117878",
                "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
                "created_at": "2023-09-06T14:20:55.117878",
                "deleted_at": null,
                "sds_section8_jsoh": null,
                "cas_list": [
                  {
                    "sds_section8_jsoh_material_id": 1762,
                    "id": 2033,
                    "created_at": "2023-09-06T14:20:55.117878",
                    "deleted_at": null,
                    "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
                    "cas_number": "1111-1111",
                    "updated_at": "2023-09-06T14:20:55.117878",
                    "material": null
                  }
                ]
              }
            ]
          }
        ],
        "sds_section8_dnel_dmel_list": [
          {
            "category_user": "消費者 ; Consumer",
            "amount": 100,
            "category_term": "Short-term",
            "amount_note": "",
            "category_dust_route": "経皮 ; Dermal",
            "amount_unit": "",
            "category_measurement": "Systemic",
            "other": "test",
            "concentration": 100,
            "created_at": "2023-09-06T14:20:55.117878",
            "id": 4407,
            "concentration_note": "",
            "updated_at": "2023-09-06T14:20:55.117878",
            "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
            "concentration_unit": "",
            "deleted_at": null,
            "sds_product_id": 6634,
            "sds": null,
            "sds_product": null,
            "material_list": [
              {
                "id": 1664,
                "sds_section8_dnel_dmel_id": 4407,
                "material_name": "-",
                "updated_at": "2023-09-06T14:20:55.117878",
                "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
                "created_at": "2023-09-06T14:20:55.117878",
                "deleted_at": null,
                "sds_section8_dnel_dmel": null,
                "cas_list": []
              }
            ]
          }
        ],
        "sds_section8_acgih_list": [
          {
            "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
            "category": "TLV-TWA",
            "concentration_note": "",
            "amount": null,
            "amount_unit": "mg/m3",
            "other": "memo",
            "updated_at": "2023-09-06T14:20:55.117878",
            "id": 3748,
            "sds_product_id": 6634,
            "concentration": 15,
            "concentration_unit": "ppm",
            "amount_note": "",
            "created_at": "2023-09-06T14:20:55.117878",
            "deleted_at": null,
            "sds": null,
            "sds_product": null,
            "material_list": [
              {
                "id": 1745,
                "sds_section8_acgih_id": 3748,
                "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
                "created_at": "2023-09-06T14:20:55.117878",
                "deleted_at": null,
                "material_name": "エタン",
                "updated_at": "2023-09-06T14:20:55.117878",
                "sds_section8_acgih": null,
                "cas_list": [
                  {
                    "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
                    "cas_number": "1111-1111",
                    "updated_at": "2023-09-06T14:20:55.117878",
                    "sds_section8_acgih_material_id": 1745,
                    "id": 2417,
                    "created_at": "2023-09-06T14:20:55.117878",
                    "deleted_at": null,
                    "material": null
                  }
                ]
              }
            ]
          }
        ],
        "sds_section9_list": [
          {
            "id": 6217,
            "sds_product_id": 6634,
            "flash_point": "",
            "form": "ガス",
            "created_at": "2023-09-06T14:20:55.117878",
            "deleted_at": null,
            "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
            "condition": "無色透明",
            "physical_condition": "気体",
            "measurement_method": "",
            "updated_at": "2023-09-06T14:20:55.117878",
            "flash_point_list": [
              {
                "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
                "flash_point_unit": "℃",
                "flash_point_max": 270,
                "flash_point_inequarity_sign_max": "<",
                "created_at": "2023-09-06T14:20:55.117878",
                "deleted_at": null,
                "sds_section9_id": 6217,
                "id": 20,
                "flash_point": "",
                "flash_point_min": -1000000,
                "flash_point_inequarity_sign_min": "≧",
                "measurement_method": "JIS",
                "updated_at": "2023-09-06T14:20:55.117878",
                "sds_section9": null
              }
            ],
            "boiling_point_list": [
              {
                "id": 20,
                "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
                "boiling_point": "",
                "boiling_point_unit": "℃",
                "boiling_point_max": -300,
                "boiling_point_inequarity_sign_max": "=",
                "created_at": "2023-09-06T14:20:55.117878",
                "deleted_at": null,
                "sds_section9_id": 6217,
                "boiling_point_min": -300,
                "boiling_point_inequarity_sign_min": "=",
                "measurement_method": "JIS",
                "updated_at": "2023-09-06T14:20:55.117878",
                "sds_section9": null
              }
            ],
            "sds": null,
            "sds_product": null
          }
        ],
        "sds_section15_list": [
          {
            "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
            "sds_product_id": 6634,
            "regulation1": "",
            "regulation3": "",
            "regulation5": "",
            "created_at": "2023-09-06T14:20:55.117878",
            "deleted_at": null,
            "id": 121,
            "law": "化学物質管理促進法 ; 化管法 ; Act on Confirmation, etc. of Release Amounts of Specific Chemical Substances in the Environment and Promotion of Improvements to the Management Thereof ; PRTR",
            "regulation2": "",
            "regulation4": "",
            "applicable": true,
            "updated_at": "2023-09-06T14:20:55.117878",
            "sds": null,
            "sds_product": null,
            "material_list": [
              {
                "id": 99,
                "sds_section15_id": 121,
                "created_at": "2023-09-06T14:20:55.117878",
                "deleted_at": null,
                "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
                "material_name": "エタン",
                "updated_at": "2023-09-06T14:20:55.117878",
                "cas_list": [
                  {
                    "sds_section15_material_id": 99,
                    "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
                    "created_at": "2023-09-06T14:20:55.117878",
                    "deleted_at": null,
                    "cas_number": "1111-1111",
                    "id": 374,
                    "updated_at": "2023-09-06T14:20:55.117878",
                    "material": null
                  }
                ],
                "sds_section15": null
              }
            ]
          },
          {
            "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
            "sds_product_id": 6634,
            "regulation1": "",
            "regulation3": "",
            "regulation5": "",
            "created_at": "2023-09-06T14:20:55.117878",
            "deleted_at": null,
            "id": 122,
            "law": "有害物質を含有する家庭用品の規制に関する法律 ; 家庭用品規制法 ; Act on the Control of Household Products Containing Harmful Substances ; -",
            "regulation2": "",
            "regulation4": "",
            "applicable": true,
            "updated_at": "2023-09-06T14:20:55.117878",
            "sds": null,
            "sds_product": null,
            "material_list": [
              {
                "id": 100,
                "sds_section15_id": 122,
                "created_at": "2023-09-06T14:20:55.117878",
                "deleted_at": null,
                "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
                "material_name": "メタン",
                "updated_at": "2023-09-06T14:20:55.117878",
                "cas_list": [
                  {
                    "sds_section15_material_id": 100,
                    "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
                    "created_at": "2023-09-06T14:20:55.117878",
                    "deleted_at": null,
                    "cas_number": "2222-2222",
                    "id": 375,
                    "updated_at": "2023-09-06T14:20:55.117878",
                    "material": null
                  }
                ],
                "sds_section15": null
              }
            ]
          },
          {
            "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
            "sds_product_id": 6634,
            "regulation1": "",
            "regulation3": "",
            "regulation5": "",
            "created_at": "2023-09-06T14:20:55.117878",
            "deleted_at": null,
            "id": 123,
            "law": "化学兵器の禁止及び特定物質の規制等に関する法律 ; 化学兵器禁止法 ; Act on Prohibition of Chemical Weapons and Control, etc. of Specific Chemicals ; -",
            "regulation2": "",
            "regulation4": "",
            "applicable": true,
            "updated_at": "2023-09-06T14:20:55.117878",
            "sds": null,
            "sds_product": null,
            "material_list": [
              {
                "id": 101,
                "sds_section15_id": 123,
                "created_at": "2023-09-06T14:20:55.117878",
                "deleted_at": null,
                "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
                "material_name": "メタン",
                "updated_at": "2023-09-06T14:20:55.117878",
                "cas_list": [
                  {
                    "sds_section15_material_id": 101,
                    "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
                    "created_at": "2023-09-06T14:20:55.117878",
                    "deleted_at": null,
                    "cas_number": "2222-2222",
                    "id": 376,
                    "updated_at": "2023-09-06T14:20:55.117878",
                    "material": null
                  }
                ],
                "sds_section15": null
              }
            ]
          },
          {
            "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
            "sds_product_id": 6634,
            "regulation1": "",
            "regulation3": "",
            "regulation5": "",
            "created_at": "2023-09-06T14:20:55.117878",
            "deleted_at": null,
            "id": 124,
            "law": "航空法 ; - ; Civil Aeronautics Act ; -",
            "regulation2": "",
            "regulation4": "",
            "applicable": true,
            "updated_at": "2023-09-06T14:20:55.117878",
            "sds": null,
            "sds_product": null,
            "material_list": [
              {
                "id": 102,
                "sds_section15_id": 124,
                "created_at": "2023-09-06T14:20:55.117878",
                "deleted_at": null,
                "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
                "material_name": "メタン",
                "updated_at": "2023-09-06T14:20:55.117878",
                "cas_list": [
                  {
                    "sds_section15_material_id": 102,
                    "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
                    "created_at": "2023-09-06T14:20:55.117878",
                    "deleted_at": null,
                    "cas_number": "2222-2222",
                    "id": 377,
                    "updated_at": "2023-09-06T14:20:55.117878",
                    "material": null
                  }
                ],
                "sds_section15": null
              }
            ]
          },
          {
            "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
            "sds_product_id": 6634,
            "regulation1": "",
            "regulation3": "",
            "regulation5": "",
            "created_at": "2023-09-06T14:20:55.117878",
            "deleted_at": null,
            "id": 125,
            "law": "悪臭防止法 ; - ; Offensive Odor Control Act ; -",
            "regulation2": "",
            "regulation4": "",
            "applicable": true,
            "updated_at": "2023-09-06T14:20:55.117878",
            "sds": null,
            "sds_product": null,
            "material_list": [
              {
                "id": 103,
                "sds_section15_id": 125,
                "created_at": "2023-09-06T14:20:55.117878",
                "deleted_at": null,
                "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
                "material_name": "メタン",
                "updated_at": "2023-09-06T14:20:55.117878",
                "cas_list": [
                  {
                    "sds_section15_material_id": 103,
                    "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
                    "created_at": "2023-09-06T14:20:55.117878",
                    "deleted_at": null,
                    "cas_number": "2222-2222",
                    "id": 378,
                    "updated_at": "2023-09-06T14:20:55.117878",
                    "material": null
                  }
                ],
                "sds_section15": null
              }
            ]
          },
          {
            "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
            "sds_product_id": 6634,
            "regulation1": "",
            "regulation3": "",
            "regulation5": "",
            "created_at": "2023-09-06T14:20:55.117878",
            "deleted_at": null,
            "id": 126,
            "law": "化粧品原料基準 ; - ; The Japanese Standards of Cosmetic Ingredients ; JSCI",
            "regulation2": "",
            "regulation4": "",
            "applicable": false,
            "updated_at": "2023-09-06T14:20:55.117878",
            "sds": null,
            "sds_product": null,
            "material_list": [
              {
                "id": 104,
                "sds_section15_id": 126,
                "created_at": "2023-09-06T14:20:55.117878",
                "deleted_at": null,
                "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
                "material_name": "-",
                "updated_at": "2023-09-06T14:20:55.117878",
                "cas_list": [],
                "sds_section15": null
              }
            ]
          },
          {
            "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
            "sds_product_id": 6634,
            "regulation1": "",
            "regulation3": "",
            "regulation5": "",
            "created_at": "2023-09-06T14:20:55.117878",
            "deleted_at": null,
            "id": 127,
            "law": "医薬部外品原料規格 ; - ; Japanese Standards of Quasi-drug Ingredients ; JSQI",
            "regulation2": "",
            "regulation4": "",
            "applicable": false,
            "updated_at": "2023-09-06T14:20:55.117878",
            "sds": null,
            "sds_product": null,
            "material_list": [
              {
                "id": 105,
                "sds_section15_id": 127,
                "created_at": "2023-09-06T14:20:55.117878",
                "deleted_at": null,
                "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
                "material_name": "-",
                "updated_at": "2023-09-06T14:20:55.117878",
                "cas_list": [],
                "sds_section15": null
              }
            ]
          }
        ]
      },
      {
        "id": 6635,
        "name": "TEST_11111",
        "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
        "created_at": "2023-09-06T14:17:59.539939",
        "updated_at": "2023-09-06T14:20:55.117878",
        "deleted_at": null,
        "sds": null,
        "sds_section1_manufacturers": [],
        "sds_section1_importers": [],
        "sds_section2_label": {
          "id": 18125,
          "sds_product_id": 6635,
          "fire": false,
          "gas": false,
          "toxic": false,
          "exclamation": false,
          "environment": false,
          "created_at": "2023-09-06T14:17:59.539939",
          "deleted_at": null,
          "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
          "bomb": false,
          "fire_circle": false,
          "corrosion": false,
          "health": false,
          "signal_words": "なし",
          "updated_at": "2023-09-06T14:20:55.117878"
        },
        "sds_section2_ghs": {
          "id": 9615,
          "gases_under_pressure": "-",
          "oxidizing_liquids": "-",
          "acute_toxicity_inhalation_gases": "-",
          "skin_sensitization": "-",
          "updated_at": "2023-09-06T14:20:55.117878",
          "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
          "flammable_liquids": "-",
          "oxidizing_solids": "-",
          "acute_toxicity_inhalation_vapours": "-",
          "germ_cell_mutagenicity": "-",
          "deleted_at": null,
          "sds_product_id": 6635,
          "flammable_solids": "-",
          "organic_peroxides": "-",
          "acute_toxicity_inhalation_dusts": "-",
          "carcinogenicity": "-",
          "explosives": "-",
          "self_reactive": "-",
          "corrosive_to_metals": "-",
          "aspiration_hazard": "-",
          "hazardous_to_the_aquatic_environment_acute": "-",
          "flammable_gases": "-",
          "pyrophoric_liquids": "-",
          "desensitized_explosives": "-",
          "acute_toxicity_inhalation_mists": "-",
          "hazardous_to_the_aquatic_environment_long_term": "-",
          "aerosols": "-",
          "pyrophoric_solids": "-",
          "acute_toxicity_oral": "-",
          "skin_corrosion_irritation": "-",
          "hazardous_to_the_ozone_layer": "-",
          "oxidizing_gases": "-",
          "self_heating": "-",
          "acute_toxicity_dermal": "-",
          "serious_eye_damage_irritation": "-",
          "created_at": "2023-09-06T14:17:59.539939",
          "substances_and_mixtures": "-",
          "respiratory_sensitization": "-"
        },
        "sds_section2_ghs_reproductive_toxicities": [],
        "sds_section2_ghs_toxicity_single_exposures": [],
        "sds_section2_ghs_toxicity_repeated_exposures": [],
        "sds_section3": {
          "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
          "composition": "なし ; None",
          "updated_at": "2023-09-06T14:20:55.117878",
          "sds_product_id": 6635,
          "id": 127,
          "created_at": "2023-09-06T14:17:59.539939",
          "deleted_at": null,
          "sds_product": null,
          "material_list": []
        },
        "sds_section8_jsoh_list": [],
        "sds_section8_dnel_dmel_list": [],
        "sds_section8_acgih_list": [],
        "sds_section9_list": [],
        "sds_section15_list": []
      },
      {
        "id": 6636,
        "name": "TEST_22222",
        "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
        "created_at": "2023-09-06T14:17:59.539939",
        "updated_at": "2023-09-06T14:20:55.117878",
        "deleted_at": null,
        "sds": null,
        "sds_section1_manufacturers": [],
        "sds_section1_importers": [],
        "sds_section2_label": {
          "id": 18126,
          "sds_product_id": 6636,
          "fire": false,
          "gas": false,
          "toxic": false,
          "exclamation": false,
          "environment": false,
          "created_at": "2023-09-06T14:17:59.539939",
          "deleted_at": null,
          "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
          "bomb": false,
          "fire_circle": false,
          "corrosion": false,
          "health": false,
          "signal_words": "なし",
          "updated_at": "2023-09-06T14:20:55.117878"
        },
        "sds_section2_ghs": {
          "id": 9616,
          "gases_under_pressure": "-",
          "oxidizing_liquids": "-",
          "acute_toxicity_inhalation_gases": "-",
          "skin_sensitization": "-",
          "updated_at": "2023-09-06T14:20:55.117878",
          "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
          "flammable_liquids": "-",
          "oxidizing_solids": "-",
          "acute_toxicity_inhalation_vapours": "-",
          "germ_cell_mutagenicity": "-",
          "deleted_at": null,
          "sds_product_id": 6636,
          "flammable_solids": "-",
          "organic_peroxides": "-",
          "acute_toxicity_inhalation_dusts": "-",
          "carcinogenicity": "-",
          "explosives": "-",
          "self_reactive": "-",
          "corrosive_to_metals": "-",
          "aspiration_hazard": "-",
          "hazardous_to_the_aquatic_environment_acute": "-",
          "flammable_gases": "-",
          "pyrophoric_liquids": "-",
          "desensitized_explosives": "-",
          "acute_toxicity_inhalation_mists": "-",
          "hazardous_to_the_aquatic_environment_long_term": "-",
          "aerosols": "-",
          "pyrophoric_solids": "-",
          "acute_toxicity_oral": "-",
          "skin_corrosion_irritation": "-",
          "hazardous_to_the_ozone_layer": "-",
          "oxidizing_gases": "-",
          "self_heating": "-",
          "acute_toxicity_dermal": "-",
          "serious_eye_damage_irritation": "-",
          "created_at": "2023-09-06T14:17:59.539939",
          "substances_and_mixtures": "-",
          "respiratory_sensitization": "-"
        },
        "sds_section2_ghs_reproductive_toxicities": [],
        "sds_section2_ghs_toxicity_single_exposures": [],
        "sds_section2_ghs_toxicity_repeated_exposures": [],
        "sds_section3": {
          "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
          "composition": "なし ; None",
          "updated_at": "2023-09-06T14:20:55.117878",
          "sds_product_id": 6636,
          "id": 128,
          "created_at": "2023-09-06T14:17:59.539939",
          "deleted_at": null,
          "sds_product": null,
          "material_list": []
        },
        "sds_section8_jsoh_list": [],
        "sds_section8_dnel_dmel_list": [],
        "sds_section8_acgih_list": [],
        "sds_section9_list": [],
        "sds_section15_list": []
      }
    ],
    "sds_section1_manufacturers": [],
    "sds_section1_importers": [],
    "sds_section8_list": [
      {
        "created_at": "2023-09-06T14:20:55.117878",
        "deleted_at": null,
        "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
        "id": 1742,
        "skin_protection": "あり",
        "updated_at": "2023-09-06T14:20:55.117878",
        "sds": null
      }
    ],
    "sds_section8_jsoh_list": [],
    "sds_section8_dnel_dmel_list": [],
    "sds_section8_acgih_list": [],
    "sds_section9_list": [],
    "sds_section14": {
      "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
      "created_at": "2023-06-23T23:19:20.082169",
      "id": 3273,
      "deleted_at": null,
      "un_number": "-",
      "updated_at": "2023-09-06T14:20:55.117878",
      "sds": null
    },
    "sds_section15_list": [],
    "sds_type": {
      "id": 4807,
      "language_id": 44,
      "is_embedded": true,
      "created_at": "2023-02-27T20:44:09.112909",
      "deleted_at": null,
      "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
      "fee": 250,
      "updated_at": "2023-07-12T14:48:14.816693",
      "sds": null
    },
    "assistant_logs": [
      {
        "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
        "started_at": "2023-09-06T14:12:08.450832",
        "created_at": "2023-09-05T22:26:07.516082",
        "deleted_at": null,
        "user_id": "1b98e187-00e2-4c95-977e-bffe577e9c46",
        "id": 386,
        "ended_at": null,
        "updated_at": "2023-09-05T22:26:07.516207",
        "user": {
          "deleted_at": null,
          "phone": "+81123111111",
          "first_name": "史彦",
          "hashed_password": "$2b$12$NCGE3JkwYbPFh9P.yPShVeqcHRedDegjoyyMK8o6I2fXgACLWK/1u",
          "last_name": "小田",
          "is_active": true,
          "middle_name": "admin",
          "company_id": "3b4783df-262b-4f7e-9444-8064962cfd90",
          "email": "f-oda@good-mgr.com",
          "role_id": 9000000,
          "uuid": "1b98e187-00e2-4c95-977e-bffe577e9c46",
          "department": "開発",
          "created_at": "2023-04-06T09:38:25.681341",
          "position": "リーダー",
          "updated_at": "2023-07-12T13:23:36.079249"
        }
      }
    ],
    "assistant_log_cross_checks": [
        {
          "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
          "started_at": "2023-09-06T14:12:08.450832",
          "created_at": "2023-09-05T22:26:07.516082",
          "deleted_at": null,
          "user_id": "1b98e187-00e2-4c95-977e-bffe577e9c46",
          "id": 386,
          "ended_at": null,
          "updated_at": "2023-09-05T22:26:07.516207",
          "user": {
            "deleted_at": null,
            "phone": "+81123111111",
            "first_name": "史彦",
            "hashed_password": "$2b$12$NCGE3JkwYbPFh9P.yPShVeqcHRedDegjoyyMK8o6I2fXgACLWK/1u",
            "last_name": "小田",
            "is_active": true,
            "middle_name": "admin",
            "company_id": "3b4783df-262b-4f7e-9444-8064962cfd90",
            "email": "f-oda@good-mgr.com",
            "role_id": 9000000,
            "uuid": "1b98e187-00e2-4c95-977e-bffe577e9c46",
            "department": "開発",
            "created_at": "2023-04-06T09:38:25.681341",
            "position": "リーダー",
            "updated_at": "2023-07-12T13:23:36.079249"
          }
        }
    ],
    "assistant_log_cannot_analysis": [],
    "assistant_log_section8_list": []
}

export const initialStateResponse = {
    "id": 4359,
    "published_at": null,
    "company_id": "3b4783df-262b-4f7e-9444-8064962cfd90",
    "revised_at": null,
    "name": "realdata.pdf",
    "created_at": "2023-06-23T23:19:08.081621",
    "timestamp": 1687529952,
    "updated_at": "2023-09-06T14:17:59.539939",
    "updated_by": "1b98e187-00e2-4c95-977e-bffe577e9c46",
    "deleted_at": null,
    "status_id": 30000,
    "uuid": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
    "note": "備考欄",
    "sds_products": [],
    "sds_section1_manufacturers": [],
    "sds_section1_importers": [],
    "sds_section8_list": [
      {
        "created_at": "2023-09-06T14:20:55.117878",
        "deleted_at": null,
        "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
        "id": 1742,
        "skin_protection": "なし",
        "updated_at": "2023-09-06T14:20:55.117878",
        "sds": null
      }
    ],
    "sds_section8_jsoh_list": [],
    "sds_section8_dnel_dmel_list": [],
    "sds_section8_acgih_list": [],
    "sds_section9_list": [],
    "sds_section14": {
      "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
      "created_at": "2023-06-23T23:19:20.082169",
      "id": 3273,
      "deleted_at": null,
      "un_number": "",
      "updated_at": "2023-09-06T14:20:55.117878",
      "sds": null
    },
    "sds_section15_list": [],
    "sds_type": {
      "id": 4807,
      "language_id": 44,
      "is_embedded": true,
      "created_at": "2023-02-27T20:44:09.112909",
      "deleted_at": null,
      "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
      "fee": 250,
      "updated_at": "2023-07-12T14:48:14.816693",
      "sds": null
    },
    "assistant_logs": [
      {
        "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
        "started_at": "2023-09-06T14:12:08.450832",
        "created_at": "2023-09-05T22:26:07.516082",
        "deleted_at": null,
        "user_id": "1b98e187-00e2-4c95-977e-bffe577e9c46",
        "id": 386,
        "ended_at": null,
        "updated_at": "2023-09-05T22:26:07.516207",
        "user": {
          "deleted_at": null,
          "phone": "+81123111111",
          "first_name": "史彦",
          "hashed_password": "$2b$12$NCGE3JkwYbPFh9P.yPShVeqcHRedDegjoyyMK8o6I2fXgACLWK/1u",
          "last_name": "小田",
          "is_active": true,
          "middle_name": "admin",
          "company_id": "3b4783df-262b-4f7e-9444-8064962cfd90",
          "email": "f-oda@good-mgr.com",
          "role_id": 9000000,
          "uuid": "1b98e187-00e2-4c95-977e-bffe577e9c46",
          "department": "開発",
          "created_at": "2023-04-06T09:38:25.681341",
          "position": "リーダー",
          "updated_at": "2023-07-12T13:23:36.079249"
        }
      }
    ],
    "assistant_log_cross_checks": [
        {
          "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
          "started_at": "2023-09-06T14:12:08.450832",
          "created_at": "2023-09-05T22:26:07.516082",
          "deleted_at": null,
          "user_id": "1b98e187-00e2-4c95-977e-bffe577e9c46",
          "id": 386,
          "ended_at": null,
          "updated_at": "2023-09-05T22:26:07.516207",
          "user": {
            "deleted_at": null,
            "phone": "+81123111111",
            "first_name": "史彦",
            "hashed_password": "$2b$12$NCGE3JkwYbPFh9P.yPShVeqcHRedDegjoyyMK8o6I2fXgACLWK/1u",
            "last_name": "小田",
            "is_active": true,
            "middle_name": "admin",
            "company_id": "3b4783df-262b-4f7e-9444-8064962cfd90",
            "email": "f-oda@good-mgr.com",
            "role_id": 9000000,
            "uuid": "1b98e187-00e2-4c95-977e-bffe577e9c46",
            "department": "開発",
            "created_at": "2023-04-06T09:38:25.681341",
            "position": "リーダー",
            "updated_at": "2023-07-12T13:23:36.079249"
          }
        }
    ],
    "assistant_log_cannot_analysis": [],
    "assistant_log_section8_list": []
}
