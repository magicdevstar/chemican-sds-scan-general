import {
    SdsProduct,
    SdsSection1Importer,
    SdsSection1Manufacturer,
    SdsSection2,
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
    const sdsSection2List: Array<SdsSection2> = [];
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
        sdsSection2List.push({
            id: sectionId,
            sds_id: sdsId,
            sds_product_id: productId,
            item_id: sectionId,
            category_id: sectionId,
            sds_section2_hazard_list: [],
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
            text: '',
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
        sds_section2_list: sdsSection2List,
        sds_section8_acgih_list: sdsSection8ACGIHList,
        sds_section8_jsoh_list: sdsSection8JSOHList,
        sds_section8_dnel_dmel_list: sdsSection8DNELDMELList,
        sds_section9_list: sdsSection9List,
        sds_section15_list: sdsSection15List,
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
            composition_id: 0,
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
        "sds_section2_list": [],
        "sds_section3": {
          "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
          "composition_id": 100,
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
            "text": '',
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
            "text": '',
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
            "text": '',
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
            "text": '',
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
            "text": '',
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
            "text": '',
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
            "text": '',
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
        "sds_section2_list": [],
        "sds_section3": {
          "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
          "composition_id": 100,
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
        "sds_section2_list": [],
        "sds_section3": {
          "sds_id": "728ba2b2-f0f3-4286-a500-4557b7f77adc",
          "composition_id": 100,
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
