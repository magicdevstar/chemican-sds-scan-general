import uuid
import time
from datetime import datetime

import pytest
from sqlalchemy.orm import Session

from app import crud, models, schemas
from app.models.sds import Sds
from app.models.sds_product import SdsProduct
from app.models.sds_product_code import SdsProductCode
from app.models.sds_type import SdsType
from app.constant.enum import LanguageId, StatusId, PlanId, Section2GHSItemId, Section2GHSCategoryId, Section2GHSHazardId, RoleId
from app.tests.utils.company import create_user_v2
from fastapi.testclient import TestClient

HAZARD_ID = Section2GHSHazardId.DEFAULT
SECTION2_ITEM_ID = Section2GHSItemId.FLAMMABLE_LIQUIDS
SECTION2_CATEGORY_ID = Section2GHSCategoryId.FLAMMABLE_LIQUIDS_CATEGORY_1
LAW_ID = 0
REGULATION_ID = 0
PICTOGRAM_IDS = [1, 2, 3]
PRECAUTIONARY_STATEMENT_IDS = [4, 5, 6]
TEMPERATURE_UNIT_ID = 100
INEQUALITY_SIGN_ID = 0
COMPOSITION_ID = 0
ACGIH_CATEGORY_ID = 0
JSOH_CATEGORY_CONCENTRATION_ID = 0
JSOH_CATEGORY_DUST_ID = 0
JSOH_CATEGORY_DUST_RESPIRABLE_ID = 0
DNEL_CATEGORY_USER_ID = 0
DNEL_CATEGORY_TERM_ID = 0
DNEL_CATEGORY_DUST_ROUTE_ID = 0
DNEL_CATEGORY_MEASUREMENT_ID = 0

def test_get_hash_matches(db: Session):
    """Test the get_hash_matches function that finds SDS records matching hash values."""
    # Create test company
    company_uuid = str(uuid.uuid4())
    company = models.Company(
        uuid=company_uuid,
        name="Test Company",
        plan_id=PlanId.PAID_100,
        customer_id="test_customer_id",
        next_paid_at=datetime.now(),
        phone="123-456-7890"
    )
    db.add(company)
    db.flush()
    
    # Create a test SDS with a hash value
    sds_uuid1 = str(uuid.uuid4())
    test_hash = "test_hash_12345"
    sds1 = Sds(
        uuid=sds_uuid1,
        company_id=company_uuid,
        status_id=StatusId.SECOND_CHECK_DONE,
        hash_value=test_hash,
        name="Test SDS 1",
        timestamp=int(time.time())
    )
    db.add(sds1)
    
    # Create another SDS with a different hash value
    sds_uuid2 = str(uuid.uuid4())
    sds2 = Sds(
        uuid=sds_uuid2,
        company_id=company_uuid,
        status_id=StatusId.SECOND_CHECK_DONE,
        hash_value="different_hash",
        name="Test SDS 2",
        timestamp=int(time.time())
    )
    db.add(sds2)
    db.commit()
    
    # Create a list of SDS items to check for hash matches
    class MockSdsFileWithTag:
        def __init__(self, sds_uuid, hash_value=None):
            self.sds_uuid = sds_uuid
            if hash_value:
                self.hash_value = hash_value
    
    # Case 1: One matching hash
    sds_list = [
        MockSdsFileWithTag(str(uuid.uuid4()), test_hash),
        MockSdsFileWithTag(str(uuid.uuid4()), "non_existing_hash")
    ]
    
    result = crud.sds_copy_by_hash.get_hash_matches(db, sds_list)
    
    assert len(result) == 1
    assert sds_list[0].sds_uuid in result
    assert result[sds_list[0].sds_uuid].hash_value == test_hash
    
    # Case 2: No hash value provided
    sds_list_no_hash = [MockSdsFileWithTag(str(uuid.uuid4()))]
    result_no_hash = crud.sds_copy_by_hash.get_hash_matches(db, sds_list_no_hash)
    
    assert len(result_no_hash) == 0


def test_perform_sds_deep_copy(db: Session, client: TestClient):
    """Test the perform_sds_deep_copy function that copies SDS data between records."""
    # Create test company
    company_uuid = str(uuid.uuid4())
    company = models.Company(
        uuid=company_uuid,
        name="Test Company",
        plan_id=PlanId.PAID_100,
        customer_id="test_customer_id",
        next_paid_at=datetime.now(),
        phone="123-456-7890"
    )
    db.add(company)
    db.flush()

    # Create the entire SDS structure
    sds_uuid = str(uuid.uuid4())
    user_info = create_user_v2(db=db, client=client, company_id=company_uuid, role_id=RoleId.USER_ADMIN)
    user = user_info["user"]
    sds_in = schemas.sds.SdsCreate(
        id=0,
        uuid=sds_uuid,
        company_id=company_uuid,
        created_by=user.uuid,
        updated_by=user.uuid,
        deleted_at=None,
        name="Source SDS",
        replaced_name="Source SDS",
        timestamp=int(time.time()),
        published_at=datetime(2015, 4, 14).date(),
        revised_at=datetime(2020, 4, 14).date(),
        status_id=StatusId.SECOND_CHECK_DONE,
        note="",
        admin_note="管理者用メモ",
        sds_products=[
            schemas.sds_product.SdsProductCreate(
                id=i+1,
                name=f"製品{i+1}",
                sds_id=sds_uuid,
                deleted_at=None,
                sds_section2_label=schemas.sds_section2_label.SdsSection2LabelCreate(
                    sds_id=sds_uuid,
                    sds_product_id=i+1,
                    bomb=False,
                    fire=False,
                    fire_circle=False,
                    gas=False,
                    toxic=False,
                    corrosion=False,
                    exclamation=False,
                    health=False,
                    environment=False,
                    signal_words="",
                ),
                sds_section2_list=[
                    schemas.sds_section2.SdsSection2Create(
                        id=j+1,
                        sds_id=sds_uuid,
                        sds_product_id=i+1,
                        deleted_at=None,
                        item_id=SECTION2_ITEM_ID,
                        category_id=SECTION2_CATEGORY_ID,
                        sds_section2_hazard_list=[
                            schemas.sds_section2.SdsSection2HazardCreate(
                                id=k+1,
                                sds_id=sds_uuid,
                                sds_section2_id=j+1,
                                hazard_id=HAZARD_ID
                            ) for k in range(5)
                        ],
                    )
                    for j in range(Section2GHSItemId.EXPLOSIVES, Section2GHSItemId.HAZARDOUS_TO_THE_OZONE_LAYER, 1000)
                ],
                sds_section3=schemas.sds_section3.SdsSection3Create(
                    id=i+1,
                    sds_id=sds_uuid,
                    sds_product_id=i+1,
                    deleted_at=None,
                    composition_id=COMPOSITION_ID,
                    synonyms=["a"],
                    aliases=["b"],
                    chemical_properties=["c"],
                    material_list=[
                        schemas.sds_section3.SdsSection3MaterialCreate(
                            id=m+1,
                            sds_id=sds_uuid,
                            sds_section3_id=i+1,
                            material_name=f"Material {m+1}",
                            concentration=f"{10*m+1}% >",
                            encs_number=f"ENC{m+1}",
                            ishl_number=f"ISH{m+1}",
                            is_stated=True,
                            concentration_inequality_sign=INEQUALITY_SIGN_ID,
                            concentration_unit="%",
                            concentration_min=2.5 + m,
                            concentration_max=90.5 + m,
                            cas_list=[
                                schemas.sds_section3.SdsSection3CasCreate(
                                    sds_id=sds_uuid,
                                    cas_number=f"50-00-{c}",
                                    deleted_at=None,
                                    sds_section3_material_id=m+1
                                ) for c in range(1, 4)
                            ],
                        ) for m in range(3)
                    ],
                    impurity_list=[
                        schemas.sds_section3.SdsSection3ImpurityMaterialCreate(
                            id=im+1,
                            sds_id=sds_uuid,
                            sds_section3_id=i+1,
                            material_name=f"Impurity {im+1}",
                            concentration=f"{im+0.5}%",
                            encs_number=f"IENC{im+1}",
                            ishl_number=f"IISH{im+1}",
                            is_stated=False,
                            concentration_inequality_sign=2,
                            concentration_unit="ppm",
                            concentration_min=0.2 * (im+1),
                            concentration_max=2.0 * (im+1),
                            cas_list=[
                                schemas.sds_section3.SdsSection3ImpurityCasCreate(
                                    sds_id=sds_uuid,
                                    cas_number=f"222-333-44{im+1}",
                                    deleted_at=None,
                                    sds_section3_impurity_material_id=im+1
                                )
                            ]
                        ) for im in range(2)
                    ],
                ),
                sds_section1_importers=[
                    schemas.sds_section1.SdsSection1ImporterCreate(
                        sds_id=sds_uuid,
                        sds_product_id=i+1,
                        name=f"Importer {i+1}-{im+1}",
                        address=f"Importer Address {i+1}-{im+1}",
                        department=f"Importer Department {i+1}",
                        phone=f"012-333-33{i+1}{im+1}",
                        email=f"importer{i+1}{im+1}@example.com",
                        id=im+1
                    ) for im in range(3)
                ],
                sds_section1_manufacturers=[
                    schemas.sds_section1.SdsSection1ManufacturerCreate(
                        sds_id=sds_uuid,
                        sds_product_id=i+1,
                        name=f"Manufacturer {i+1}-{ma+1}",
                        address=f"Manufacturer Address {i+1}-{ma+1}",
                        department=f"Manufacturer Department {i+1}",
                        phone=f"084-587-82{i+1:02}{ma+1}",
                        email=f"manufacturer{i+1}{ma+1}@example.com",
                        id=ma+1
                    ) for ma in range(3)
                ],
                sds_section8_jsoh_list=[
                    schemas.sds_section8.SdsSection8JSOHCreate(
                        sds_id=sds_uuid,
                        sds_product_id=i+1,
                        category_concentration_id=JSOH_CATEGORY_CONCENTRATION_ID,
                        category_dust_id=JSOH_CATEGORY_DUST_ID,
                        category_dust_respirable_id=JSOH_CATEGORY_DUST_RESPIRABLE_ID,
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="コメント",
                        material_list=[
                            schemas.sds_section8.SdsSection8JSOHMaterialCreate(
                                sds_id=sds_uuid,
                                material_name=f"JSOH Material {m+1}",
                                id=m+1,
                                cas_list=[
                                    schemas.sds_section8.SdsSection8JSOHCasCreate(
                                        sds_id=sds_uuid,
                                        cas_number=f"50-00-{c}",
                                        sds_section8_jsoh_material_id=m+1
                                    ) for c in range(1, 4)
                                ],
                            ) for m in range(3)
                        ],
                    )
                ],
                sds_section8_dnel_dmel_list=[
                    schemas.sds_section8.SdsSection8DNELDMELCreate(
                        sds_id=sds_uuid,
                        sds_product_id=i+1,
                        category_user_id=DNEL_CATEGORY_USER_ID,
                        category_term_id=DNEL_CATEGORY_TERM_ID,
                        category_dust_route_id=DNEL_CATEGORY_DUST_ROUTE_ID,
                        category_measurement_id=DNEL_CATEGORY_MEASUREMENT_ID,
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="その他",
                        material_list=[
                            schemas.sds_section8.SdsSection8DNELDMELMaterialCreate(
                                sds_id=sds_uuid,
                                material_name=f"DNEL Material {m+1}",
                                id=m+1,
                                cas_list=[
                                    schemas.sds_section8.SdsSection8DNELDMELCasCreate(
                                        sds_id=sds_uuid,
                                        cas_number=f"50-00-{c}",
                                        sds_section8_dnel_dmel_material_id=m+1
                                    ) for c in range(1, 4)
                                ],
                            ) for m in range(3)
                        ],
                    )
                ],
                sds_section8_acgih_list=[
                    schemas.sds_section8.SdsSection8ACGIHCreate(
                        sds_id=sds_uuid,
                        category_id=ACGIH_CATEGORY_ID,
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="コメント",
                        material_list=[
                            schemas.sds_section8.SdsSection8ACGIHMaterialCreate(
                                sds_id=sds_uuid,
                                material_name=f"ACGIH Material {m+1}",
                                id=m+1,
                                cas_list=[
                                    schemas.sds_section8.SdsSection8ACGIHCasCreate(
                                        sds_id=sds_uuid,
                                        cas_number=f"50-00-{c}",
                                        sds_section8_acgih_material_id=m+1
                                    ) for c in range(1, 4)
                                ],
                            ) for m in range(3)
                        ],
                    )
                ],
                sds_section9_list=[
                    schemas.sds_section9.SdsSection9Create(
                        sds_id=sds_uuid,
                        sds_product_id=i+1,
                        condition=f"Condition {i+1}",
                        physical_condition=f"Physical {i+1}",
                        form=f"Form {i+1}",
                        id=i+1
                    ) for i in range(3)
                ],
                sds_section9_flash_point_list=[
                    schemas.sds_section9.SdsSection9FlashPointCreate(
                        sds_id=sds_uuid,
                        sds_product_id=i+1,
                        unit_id=TEMPERATURE_UNIT_ID,
                        flash_point_min=k,
                        flash_point_max=k,
                        flash_point_inequality_sign=INEQUALITY_SIGN_ID,
                        measurement_method=f"{k}",
                        id=k+1
                    )
                    for k in range(3)
                ],
                sds_section9_boiling_point_list=[
                    schemas.sds_section9.SdsSection9BoilingPointCreate(
                        sds_id=sds_uuid,
                        sds_product_id=i+1,
                        unit_id=TEMPERATURE_UNIT_ID,
                        boiling_point_min=k,
                        boiling_point_max=k,
                        boiling_point_inequality_sign=INEQUALITY_SIGN_ID,
                        measurement_method=f"{k}",
                        id=k+1
                    )
                    for k in range(3)
                ],
                sds_section15_list=[
                    schemas.sds_section15.SdsSection15Create(
                        sds_id=sds_uuid,
                        sds_product_id=i+1,
                        law_id=LAW_ID,
                        regulation1_id=REGULATION_ID,
                        regulation2_id=REGULATION_ID,
                        regulation3_id=REGULATION_ID,
                        regulation4_id=REGULATION_ID,
                        regulation5_id=REGULATION_ID,
                        applicable=True,
                        text=f"AI入力 {i+1}",
                        material_list=[
                            schemas.sds_section15.SdsSection15MaterialCreate(
                                sds_id=sds_uuid,
                                material_name=f"Section15 Material {m+1}",
                                id=m+1,
                                cas_list=[
                                    schemas.sds_section15.SdsSection15CasCreate(
                                        sds_id=sds_uuid,
                                        cas_number=f"50-00-{c}",
                                        sds_section15_material_id=m+1
                                    ) for c in range(1, 4)
                                ],
                            ) for m in range(3)
                        ],
                        id=i+1
                    ) for i in range(3)
                ],
            )
            for i in range(2)
        ],
        sds_section8_list=[
            schemas.sds_section8.SdsSection8Create(
                id=i+1,
                sds_id=sds_uuid,
                skin_protection=f"Skin Protection {i+1}",
            ) for i in range(3)
        ],
        sds_section14=schemas.sds_section14.SdsSection14Create(
            sds_id=sds_uuid, un_number="1294",
        ),
        sds_type=schemas.sds_type.SdsTypeCreate(
            sds_id=sds_uuid,
            language_id=LanguageId.JA,
            fee=0,
            is_embedded=False,
            deleted_at=None,
        ),
    )
    
    sds = crud.sds.create(db=db, obj_in=sds_in)
    db.commit()

    # Add product codes directly to the DB for each product
    for i, product in enumerate(sds.sds_products):
        db.add(SdsProductCode(
            uuid=str(uuid.uuid4()),
            product_code=f"CODE{i+1}-A",
            sds_id=sds.uuid
        ))
        db.add(SdsProductCode(
            uuid=str(uuid.uuid4()),
            product_code=f"CODE{i+1}-B",
            sds_id=sds.uuid
        ))
    db.commit()

    # Create target SDS
    target_sds_uuid = str(uuid.uuid4())
    target_sds = Sds(
        uuid=target_sds_uuid,
        company_id=company_uuid,
        status_id=StatusId.SECOND_CHECK_DONE,
        name="Target SDS",
        timestamp=int(time.time())
    )
    db.add(target_sds)
    db.commit()
    
    crud.sds_copy_by_hash.perform_deep_copy(db, target_sds, sds)
    db.flush()
    db.commit()

    # Assert SdsProductCode not copied (product code are company specific so they are not copied)
    product_code_tgt = db.query(models.SdsProductCode).filter(models.SdsProductCode.sds_id == target_sds_uuid).all()
    assert len(product_code_tgt) == 0

    # Assert SdsProduct
    products_src = db.query(models.SdsProduct).filter(models.SdsProduct.sds_id == sds_uuid).all()
    products_tgt = db.query(models.SdsProduct).filter(models.SdsProduct.sds_id == target_sds_uuid).all()
    assert len(products_tgt) == len(products_src)
    for src, tgt in zip(sorted(products_src, key=lambda x: x.id), sorted(products_tgt, key=lambda x: x.id)):
        assert src.name == tgt.name

    # Assert SdsSection1Manufacturer
    manufacturers_src = db.query(models.SdsSection1Manufacturer).filter(models.SdsSection1Manufacturer.sds_id == sds_uuid).all()
    manufacturers_tgt = db.query(models.SdsSection1Manufacturer).filter(models.SdsSection1Manufacturer.sds_id == target_sds_uuid).all()
    assert len(manufacturers_tgt) == len(manufacturers_src)
    for src, tgt in zip(sorted(manufacturers_src, key=lambda x: x.id), sorted(manufacturers_tgt, key=lambda x: x.id)):
        assert src.name == tgt.name
        assert src.address == tgt.address
        assert src.department == tgt.department
        assert src.phone == tgt.phone
        assert src.email == tgt.email

    # Assert SdsSection1Importer
    importers_src = db.query(models.SdsSection1Importer).filter(models.SdsSection1Importer.sds_id == sds_uuid).all()
    importers_tgt = db.query(models.SdsSection1Importer).filter(models.SdsSection1Importer.sds_id == target_sds_uuid).all()
    assert len(importers_tgt) == len(importers_src)
    for src, tgt in zip(sorted(importers_src, key=lambda x: x.id), sorted(importers_tgt, key=lambda x: x.id)):
        assert src.name == tgt.name
        assert src.address == tgt.address
        assert src.department == tgt.department
        assert src.phone == tgt.phone
        assert src.email == tgt.email

    # Assert SdsSection2
    section2_src = db.query(models.SdsSection2).filter(models.SdsSection2.sds_id == sds_uuid).all()
    section2_tgt = db.query(models.SdsSection2).filter(models.SdsSection2.sds_id == target_sds_uuid).all()
    assert len(section2_tgt) == len(section2_src)
    for src, tgt in zip(sorted(section2_src, key=lambda x: x.id), sorted(section2_tgt, key=lambda x: x.id)):
        assert src.sds_product_id is not None
        assert src.item_id == tgt.item_id
        assert src.category_id == tgt.category_id

    # Assert SdsSection2Hazard
    section2_hazard_src = db.query(models.SdsSection2Hazard).filter(models.SdsSection2Hazard.sds_id == sds_uuid).all()
    section2_hazard_tgt = db.query(models.SdsSection2Hazard).filter(models.SdsSection2Hazard.sds_id == target_sds_uuid).all()
    assert len(section2_hazard_tgt) == len(section2_hazard_src)
    for src, tgt in zip(sorted(section2_hazard_src, key=lambda x: x.id), sorted(section2_hazard_tgt, key=lambda x: x.id)):
        assert src.hazard_id == tgt.hazard_id

    # Assert SdsSection2Label
    section2_label_src = db.query(models.SdsSection2Label).filter(models.SdsSection2Label.sds_id == sds_uuid).all()
    section2_label_tgt = db.query(models.SdsSection2Label).filter(models.SdsSection2Label.sds_id == target_sds_uuid).all()
    assert len(section2_label_tgt) == len(section2_label_src)
    for src, tgt in zip(sorted(section2_label_src, key=lambda x: x.id), sorted(section2_label_tgt, key=lambda x: x.id)):
        assert src.signal_words == tgt.signal_words
        assert src.bomb == tgt.bomb
        assert src.fire == tgt.fire
        assert src.fire_circle == tgt.fire_circle
        assert src.gas == tgt.gas
        assert src.toxic == tgt.toxic
        assert src.corrosion == tgt.corrosion
        assert src.exclamation == tgt.exclamation
        assert src.health == tgt.health
        assert src.environment == tgt.environment

    # Assert SdsSection3
    section3_src = db.query(models.SdsSection3).filter(models.SdsSection3.sds_id == sds_uuid).all()
    section3_tgt = db.query(models.SdsSection3).filter(models.SdsSection3.sds_id == target_sds_uuid).all()
    assert len(section3_tgt) == len(section3_src)
    for src, tgt in zip(sorted(section3_src, key=lambda x: x.id), sorted(section3_tgt, key=lambda x: x.id)):
        assert src.composition_id == tgt.composition_id
        assert src.synonyms[0] == tgt.synonyms[0]
        assert src.aliases[0] == tgt.aliases[0]
        assert src.chemical_properties[0] == tgt.chemical_properties[0]

    # Assert SdsSection3Material
    section3_material_src = db.query(models.SdsSection3Material).filter(models.SdsSection3Material.sds_id == sds_uuid).all()
    section3_material_tgt = db.query(models.SdsSection3Material).filter(models.SdsSection3Material.sds_id == target_sds_uuid).all()
    assert len(section3_material_tgt) == len(section3_material_src)
    for src, tgt in zip(sorted(section3_material_src, key=lambda x: x.id), sorted(section3_material_tgt, key=lambda x: x.id)):
        assert src.material_name == tgt.material_name
        assert src.concentration == tgt.concentration
        assert src.encs_number == tgt.encs_number
        assert src.ishl_number == tgt.ishl_number
        assert src.is_stated == tgt.is_stated
        assert src.concentration_inequality_sign == tgt.concentration_inequality_sign
        assert src.concentration_unit == tgt.concentration_unit
        assert src.concentration_min == tgt.concentration_min
        assert src.concentration_max == tgt.concentration_max

    # Assert SdsSection3Cas
    section3_cas_src = db.query(models.SdsSection3Cas).filter(models.SdsSection3Cas.sds_id == sds_uuid).all()
    section3_cas_tgt = db.query(models.SdsSection3Cas).filter(models.SdsSection3Cas.sds_id == target_sds_uuid).all()
    assert len(section3_cas_tgt) == len(section3_cas_src)
    for src, tgt in zip(sorted(section3_cas_src, key=lambda x: x.id), sorted(section3_cas_tgt, key=lambda x: x.id)):
        assert src.cas_number == tgt.cas_number
        src_parent = next(x for x in section3_material_src if x.id == src.sds_section3_material_id)
        tgt_parent = next(x for x in section3_material_tgt if x.id == tgt.sds_section3_material_id)
        assert src_parent.material_name == tgt_parent.material_name

    # Assert SdsSection3ImpurityMaterial
    impurity_src = db.query(models.SdsSection3ImpurityMaterial).filter(models.SdsSection3ImpurityMaterial.sds_id == sds_uuid).all()
    impurity_tgt = db.query(models.SdsSection3ImpurityMaterial).filter(models.SdsSection3ImpurityMaterial.sds_id == target_sds_uuid).all()
    assert len(impurity_tgt) == len(impurity_src)
    for src, tgt in zip(sorted(impurity_src, key=lambda x: x.id), sorted(impurity_tgt, key=lambda x: x.id)):
        assert src.material_name == tgt.material_name
        assert src.concentration == tgt.concentration
        assert getattr(src, 'encs_number', None) == getattr(tgt, 'encs_number', None)
        assert getattr(src, 'ishl_number', None) == getattr(tgt, 'ishl_number', None)
        assert getattr(src, 'is_stated', None) == getattr(tgt, 'is_stated', None)
        assert getattr(src, 'concentration_inequality_sign', None) == getattr(tgt, 'concentration_inequality_sign', None)
        assert getattr(src, 'concentration_unit', None) == getattr(tgt, 'concentration_unit', None)
        assert getattr(src, 'concentration_min', None) == getattr(tgt, 'concentration_min', None)
        assert getattr(src, 'concentration_max', None) == getattr(tgt, 'concentration_max', None)

    # Assert SdsSection3ImpurityCas
    impurity_cas_src = db.query(models.SdsSection3ImpurityCas).filter(models.SdsSection3ImpurityCas.sds_id == sds_uuid).all()
    impurity_cas_tgt = db.query(models.SdsSection3ImpurityCas).filter(models.SdsSection3ImpurityCas.sds_id == target_sds_uuid).all()
    assert len(impurity_cas_tgt) == len(impurity_cas_src)
    for src, tgt in zip(sorted(impurity_cas_src, key=lambda x: x.id), sorted(impurity_cas_tgt, key=lambda x: x.id)):
        assert src.cas_number == tgt.cas_number
        src_parent = next(x for x in impurity_src if x.id == src.sds_section3_impurity_material_id)
        tgt_parent = next(x for x in impurity_tgt if x.id == tgt.sds_section3_impurity_material_id)
        assert src_parent.material_name == tgt_parent.material_name

    # Assert SdsSection8
    section8_src = db.query(models.SdsSection8).filter(models.SdsSection8.sds_id == sds_uuid).all()
    section8_tgt = db.query(models.SdsSection8).filter(models.SdsSection8.sds_id == target_sds_uuid).all()
    assert len(section8_tgt) == len(section8_src)
    for src, tgt in zip(sorted(section8_src, key=lambda x: x.id), sorted(section8_tgt, key=lambda x: x.id)):
        assert src.skin_protection == tgt.skin_protection

    # Assert SdsSection8ACGIH
    acgih_src = db.query(models.SdsSection8ACGIH).filter(models.SdsSection8ACGIH.sds_id == sds_uuid).all()
    acgih_tgt = db.query(models.SdsSection8ACGIH).filter(models.SdsSection8ACGIH.sds_id == target_sds_uuid).all()
    assert len(acgih_tgt) == len(acgih_src)
    for src, tgt in zip(sorted(acgih_src, key=lambda x: x.id), sorted(acgih_tgt, key=lambda x: x.id)):
        assert src.category_id == tgt.category_id
        assert src.concentration == tgt.concentration
        assert src.concentration_note == tgt.concentration_note
        assert src.concentration_unit == tgt.concentration_unit
        assert src.amount == tgt.amount
        assert src.amount_note == tgt.amount_note
        assert src.amount_unit == tgt.amount_unit
        assert src.other == tgt.other

    acgih_material_src = db.query(models.SdsSection8ACGIHMaterial).filter(models.SdsSection8ACGIHMaterial.sds_id == sds_uuid).all()
    acgih_material_tgt = db.query(models.SdsSection8ACGIHMaterial).filter(models.SdsSection8ACGIHMaterial.sds_id == target_sds_uuid).all()
    assert len(acgih_material_tgt) == len(acgih_material_src)
    for src, tgt in zip(sorted(acgih_material_src, key=lambda x: x.id), sorted(acgih_material_tgt, key=lambda x: x.id)):
        assert src.material_name == tgt.material_name
        src_parent = next(x for x in acgih_src if x.id == src.sds_section8_acgih_id)
        tgt_parent = next(x for x in acgih_tgt if x.id == tgt.sds_section8_acgih_id)
        assert src_parent.category_id == tgt_parent.category_id
        assert src_parent.concentration == tgt_parent.concentration

    acgih_cas_src = db.query(models.SdsSection8ACGIHCas).filter(models.SdsSection8ACGIHCas.sds_id == sds_uuid).all()
    acgih_cas_tgt = db.query(models.SdsSection8ACGIHCas).filter(models.SdsSection8ACGIHCas.sds_id == target_sds_uuid).all()
    assert len(acgih_cas_tgt) == len(acgih_cas_src)
    for src, tgt in zip(sorted(acgih_cas_src, key=lambda x: x.id), sorted(acgih_cas_tgt, key=lambda x: x.id)):
        assert src.cas_number == tgt.cas_number
        src_parent = next(x for x in acgih_material_src if x.id == src.sds_section8_acgih_material_id)
        tgt_parent = next(x for x in acgih_material_tgt if x.id == tgt.sds_section8_acgih_material_id)
        assert src_parent.material_name == tgt_parent.material_name

    # Assert SdsSection8JSOH
    jsoh_src = db.query(models.SdsSection8JSOH).filter(models.SdsSection8JSOH.sds_id == sds_uuid).all()
    jsoh_tgt = db.query(models.SdsSection8JSOH).filter(models.SdsSection8JSOH.sds_id == target_sds_uuid).all()
    assert len(jsoh_tgt) == len(jsoh_src)
    for src, tgt in zip(sorted(jsoh_src, key=lambda x: x.id), sorted(jsoh_tgt, key=lambda x: x.id)):
        assert src.category_concentration_id == tgt.category_concentration_id
        assert src.category_dust_id == tgt.category_dust_id
        assert src.category_dust_respirable_id == tgt.category_dust_respirable_id
        assert src.concentration == tgt.concentration
        assert src.concentration_note == tgt.concentration_note
        assert src.concentration_unit == tgt.concentration_unit
        assert src.amount == tgt.amount
        assert src.amount_note == tgt.amount_note
        assert src.amount_unit == tgt.amount_unit
        assert src.other == tgt.other

    jsoh_material_src = db.query(models.SdsSection8JSOHMaterial).filter(models.SdsSection8JSOHMaterial.sds_id == sds_uuid).all()
    jsoh_material_tgt = db.query(models.SdsSection8JSOHMaterial).filter(models.SdsSection8JSOHMaterial.sds_id == target_sds_uuid).all()
    assert len(jsoh_material_tgt) == len(jsoh_material_src)
    for src, tgt in zip(sorted(jsoh_material_src, key=lambda x: x.id), sorted(jsoh_material_tgt, key=lambda x: x.id)):
        assert src.material_name == tgt.material_name
        src_parent = next(x for x in jsoh_src if x.id == src.sds_section8_jsoh_id)
        tgt_parent = next(x for x in jsoh_tgt if x.id == tgt.sds_section8_jsoh_id)
        assert src_parent.category_concentration_id == tgt_parent.category_concentration_id

    jsoh_cas_src = db.query(models.SdsSection8JSOHCas).filter(models.SdsSection8JSOHCas.sds_id == sds_uuid).all()
    jsoh_cas_tgt = db.query(models.SdsSection8JSOHCas).filter(models.SdsSection8JSOHCas.sds_id == target_sds_uuid).all()
    assert len(jsoh_cas_tgt) == len(jsoh_cas_src)
    for src, tgt in zip(sorted(jsoh_cas_src, key=lambda x: x.id), sorted(jsoh_cas_tgt, key=lambda x: x.id)):
        assert src.cas_number == tgt.cas_number
        src_parent = next(x for x in jsoh_material_src if x.id == src.sds_section8_jsoh_material_id)
        tgt_parent = next(x for x in jsoh_material_tgt if x.id == tgt.sds_section8_jsoh_material_id)
        assert src_parent.material_name == tgt_parent.material_name

    # Assert SdsSection8DNELDMEL
    dnel_src = db.query(models.SdsSection8DNELDMEL).filter(models.SdsSection8DNELDMEL.sds_id == sds_uuid).all()
    dnel_tgt = db.query(models.SdsSection8DNELDMEL).filter(models.SdsSection8DNELDMEL.sds_id == target_sds_uuid).all()
    assert len(dnel_tgt) == len(dnel_src)
    for src, tgt in zip(sorted(dnel_src, key=lambda x: x.id), sorted(dnel_tgt, key=lambda x: x.id)):
        assert src.category_user_id == tgt.category_user_id
        assert src.category_term_id == tgt.category_term_id
        assert src.category_dust_route_id == tgt.category_dust_route_id
        assert src.category_measurement_id == tgt.category_measurement_id
        assert src.concentration == tgt.concentration
        assert src.concentration_note == tgt.concentration_note
        assert src.concentration_unit == tgt.concentration_unit
        assert src.amount == tgt.amount
        assert src.amount_note == tgt.amount_note
        assert src.amount_unit == tgt.amount_unit
        assert src.other == tgt.other

    dnel_material_src = db.query(models.SdsSection8DNELDMELMaterial).filter(models.SdsSection8DNELDMELMaterial.sds_id == sds_uuid).all()
    dnel_material_tgt = db.query(models.SdsSection8DNELDMELMaterial).filter(models.SdsSection8DNELDMELMaterial.sds_id == target_sds_uuid).all()
    assert len(dnel_material_tgt) == len(dnel_material_src)
    for src, tgt in zip(sorted(dnel_material_src, key=lambda x: x.id), sorted(dnel_material_tgt, key=lambda x: x.id)):
        assert src.material_name == tgt.material_name
        src_parent = next(x for x in dnel_src if x.id == src.sds_section8_dnel_dmel_id)
        tgt_parent = next(x for x in dnel_tgt if x.id == tgt.sds_section8_dnel_dmel_id)
        assert src_parent.category_user_id == tgt_parent.category_user_id

    dnel_cas_src = db.query(models.SdsSection8DNELDMELCas).filter(models.SdsSection8DNELDMELCas.sds_id == sds_uuid).all()
    dnel_cas_tgt = db.query(models.SdsSection8DNELDMELCas).filter(models.SdsSection8DNELDMELCas.sds_id == target_sds_uuid).all()
    assert len(dnel_cas_tgt) == len(dnel_cas_src)
    for src, tgt in zip(sorted(dnel_cas_src, key=lambda x: x.id), sorted(dnel_cas_tgt, key=lambda x: x.id)):
        assert src.cas_number == tgt.cas_number
        src_parent = next(x for x in dnel_material_src if x.id == src.sds_section8_dnel_dmel_material_id)
        tgt_parent = next(x for x in dnel_material_tgt if x.id == tgt.sds_section8_dnel_dmel_material_id)
        assert src_parent.material_name == tgt_parent.material_name

    # Assert SdsSection9
    section9_src = db.query(models.SdsSection9).filter(models.SdsSection9.sds_id == sds_uuid).all()
    section9_tgt = db.query(models.SdsSection9).filter(models.SdsSection9.sds_id == target_sds_uuid).all()
    assert len(section9_tgt) == len(section9_src)
    for src, tgt in zip(sorted(section9_src, key=lambda x: x.id), sorted(section9_tgt, key=lambda x: x.id)):
        assert src.condition == tgt.condition
        assert src.physical_condition == tgt.physical_condition
        assert src.form == tgt.form

    # Assert SdsSection9FlashPoint
    section9_flash_src = db.query(models.SdsSection9FlashPoint).filter(models.SdsSection9FlashPoint.sds_id == sds_uuid).all()
    section9_flash_tgt = db.query(models.SdsSection9FlashPoint).filter(models.SdsSection9FlashPoint.sds_id == target_sds_uuid).all()
    assert len(section9_flash_tgt) == len(section9_flash_src)
    for src, tgt in zip(sorted(section9_flash_src, key=lambda x: x.id), sorted(section9_flash_tgt, key=lambda x: x.id)):
        assert src.unit_id == tgt.unit_id
        assert src.flash_point_min == tgt.flash_point_min
        assert src.flash_point_max == tgt.flash_point_max
        assert src.flash_point_inequality_sign == tgt.flash_point_inequality_sign
        assert src.measurement_method == tgt.measurement_method

    # Assert SdsSection9BoilingPoint
    section9_boil_src = db.query(models.SdsSection9BoilingPoint).filter(models.SdsSection9BoilingPoint.sds_id == sds_uuid).all()
    section9_boil_tgt = db.query(models.SdsSection9BoilingPoint).filter(models.SdsSection9BoilingPoint.sds_id == target_sds_uuid).all()
    assert len(section9_boil_tgt) == len(section9_boil_src)
    for src, tgt in zip(sorted(section9_boil_src, key=lambda x: x.id), sorted(section9_boil_tgt, key=lambda x: x.id)):
        assert src.unit_id == tgt.unit_id
        assert src.boiling_point_min == tgt.boiling_point_min
        assert src.boiling_point_max == tgt.boiling_point_max
        assert src.boiling_point_inequality_sign == tgt.boiling_point_inequality_sign
        assert src.measurement_method == tgt.measurement_method

    # Assert SdsSection14
    section14_src = db.query(models.SdsSection14).filter(models.SdsSection14.sds_id == sds_uuid).all()
    section14_tgt = db.query(models.SdsSection14).filter(models.SdsSection14.sds_id == target_sds_uuid).all()
    assert len(section14_tgt) == len(section14_src)
    for src, tgt in zip(sorted(section14_src, key=lambda x: x.id), sorted(section14_tgt, key=lambda x: x.id)):
        assert src.un_number == tgt.un_number

    # Assert SdsSection15
    section15_src = db.query(models.SdsSection15).filter(models.SdsSection15.sds_id == sds_uuid).all()
    section15_tgt = db.query(models.SdsSection15).filter(models.SdsSection15.sds_id == target_sds_uuid).all()
    def section15_key(x):
        return (
            x.law_id,
            x.regulation1_id, x.regulation2_id, x.regulation3_id,
            x.regulation4_id, x.regulation5_id,
            x.applicable,
            x.text
        )
    src_keys = set(section15_key(x) for x in section15_src)
    tgt_keys = set(section15_key(x) for x in section15_tgt)
    assert src_keys == tgt_keys

    section15_material_src = db.query(models.SdsSection15Material).filter(models.SdsSection15Material.sds_id == sds_uuid).all()
    section15_material_tgt = db.query(models.SdsSection15Material).filter(models.SdsSection15Material.sds_id == target_sds_uuid).all()
    assert len(section15_material_tgt) == len(section15_material_src)
    for src, tgt in zip(sorted(section15_material_src, key=lambda x: x.id), sorted(section15_material_tgt, key=lambda x: x.id)):
        assert src.material_name == tgt.material_name
        src_parent = next(x for x in section15_src if x.id == src.sds_section15_id)
        tgt_parent = next(x for x in section15_tgt if x.id == tgt.sds_section15_id)
        assert src_parent.law_id == tgt_parent.law_id

    section15_cas_src = db.query(models.SdsSection15Cas).filter(models.SdsSection15Cas.sds_id == sds_uuid).all()
    section15_cas_tgt = db.query(models.SdsSection15Cas).filter(models.SdsSection15Cas.sds_id == target_sds_uuid).all()
    assert len(section15_cas_tgt) == len(section15_cas_src)
    for src, tgt in zip(sorted(section15_cas_src, key=lambda x: x.id), sorted(section15_cas_tgt, key=lambda x: x.id)):
        assert src.cas_number == tgt.cas_number
        src_parent = next(x for x in section15_material_src if x.id == src.sds_section15_material_id)
        tgt_parent = next(x for x in section15_material_tgt if x.id == tgt.sds_section15_material_id)
        assert src_parent.material_name == tgt_parent.material_name

    # Assert SdsType
    sds_type_src = db.query(models.SdsType).filter(models.SdsType.sds_id == sds_uuid).all()
    sds_type_tgt = db.query(models.SdsType).filter(models.SdsType.sds_id == target_sds_uuid).all()
    assert len(sds_type_tgt) == len(sds_type_src)
    for src, tgt in zip(sorted(sds_type_src, key=lambda x: x.language_id), sorted(sds_type_tgt, key=lambda x: x.language_id)):
        assert src.language_id == tgt.language_id
        assert src.fee == tgt.fee
        assert src.is_embedded == tgt.is_embedded
    
    # Assert Published At
    src_published_at = db.query(models.Sds).filter(models.Sds.uuid == sds_uuid).first().published_at
    tgt_published_at = db.query(models.Sds).filter(models.Sds.uuid == target_sds_uuid).first().published_at
    assert src_published_at == tgt_published_at

    # Assert Revised At
    src_revised_at = db.query(models.Sds).filter(models.Sds.uuid == sds_uuid).first().revised_at
    tgt_revised_at = db.query(models.Sds).filter(models.Sds.uuid == target_sds_uuid).first().revised_at
    assert src_revised_at == tgt_revised_at

    # Verify that SdsSectionUpdatedByAi record was created for target SDS
    updated_by_ai_record = db.query(models.SdsSectionUpdatedByAi).filter(
        models.SdsSectionUpdatedByAi.sds_id == target_sds_uuid
    ).first()
    
    # Verify the record exists
    assert updated_by_ai_record is not None
    assert updated_by_ai_record.is_data_copied_via_sds_hash is True

    # Verify the fields that should be set to False
    assert updated_by_ai_record.is_updated_product is False
    assert updated_by_ai_record.is_updated_section1 is False
    assert updated_by_ai_record.is_updated_section2_ghs is False
    assert updated_by_ai_record.is_updated_section2_label is False
    assert updated_by_ai_record.is_updated_section3 is False
    assert updated_by_ai_record.is_updated_section8 is False
    assert updated_by_ai_record.is_updated_section8_acgih is False
    assert updated_by_ai_record.is_updated_section8_jsoh is False
    assert updated_by_ai_record.is_updated_section8_dnel_dmel is False
    assert updated_by_ai_record.is_updated_section9 is False
    assert updated_by_ai_record.is_updated_section14 is False
    assert updated_by_ai_record.is_updated_section15 is False
    assert updated_by_ai_record.is_updated_section0 is False
