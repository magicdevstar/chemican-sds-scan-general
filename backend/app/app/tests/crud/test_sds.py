from datetime import datetime, timedelta, timezone
import uuid, time
from typing import Optional
from fastapi.testclient import TestClient

from app.tests.utils.company import create_company_v2, create_user_v2
import pytest
from app import crud
from app.constant.enum import Section2GHSCategoryId, Section2GHSItemId, StatusId
from app.models import (Sds, SdsProduct, SdsSection2, SdsSection3,
                        SdsSection3Material, SdsSection8ACGIH,
                        SdsSection8ACGIHMaterial, SdsSection8DNELDMEL,
                        SdsSection8DNELDMELMaterial, SdsSection8JSOH,
                        SdsSection8JSOHMaterial, SdsSection15,
                        SdsSection15Material, SdsSection1Manufacturer)
from app.schemas.sds import (
    SdsCreate,
    SdsProductCreate,
    SdsSection8Create,
    SdsSection14Create,
)
from app.schemas.sds_section1 import SdsSection1ManufacturerCreate
from app.schemas.sds_section2_label import SdsSection2LabelCreate
from app.schemas.sds_section2 import SdsSection2Create
from app.schemas.sds_section3 import (
    SdsSection3Create,
    SdsSection3MaterialCreate,
    SdsSection3CasCreate,)
from app.models import (Sds, SdsProduct, SdsSection2, SdsSection3,
                        SdsSection3Material, SdsSection3ImpurityMaterial,
                        SdsSection8ACGIH, SdsSection8ACGIHMaterial,
                        SdsSection8DNELDMEL, SdsSection8DNELDMELMaterial,
                        SdsSection8JSOH, SdsSection8JSOHMaterial,
                        SdsSection15, SdsSection15Material,
                        SdsSection1Manufacturer)
from sqlalchemy.orm import Session, subqueryload


def test_get_sds(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_second_check_done,
    create_sds_same_company_different_uuid,
    teardown,
) -> None:
    sds: Optional[Sds] = crud.sds.get_sds(
        db,
        uuid=create_sds_second_check_done.uuid,
        has_product=True,
        has_section1=True,
        has_section2=True,
        has_section3=True,
        has_section8=True,
        has_section8_acgih=True,
        has_section8_jsoh=True,
        has_section8_dnel_dmel=True,
        has_section9=True,
        has_section14=True,
        has_section15=True,
        has_assistant_log=True,
        has_assistant_log_cross_check=True,
        has_assistant_log_cannot_analysis=True,
        has_sds_type=True,
    )
    if sds is None:
        raise Exception("sds is None")

    assert sds.id == create_sds_second_check_done.id
    assert sds.uuid == create_sds_second_check_done.uuid
    assert sds.name == create_sds_second_check_done.name
    assert sds.replaced_name == create_sds_second_check_done.replaced_name
    assert sds.timestamp == create_sds_second_check_done.timestamp
    assert sds.company_id == create_sds_second_check_done.company_id
    assert sds.updated_by == create_sds_second_check_done.updated_by
    assert sds.published_at == create_sds_second_check_done.published_at
    assert sds.revised_at == create_sds_second_check_done.revised_at
    assert sds.note == create_sds_second_check_done.note
    assert sds.admin_note == create_sds_second_check_done.admin_note
    assert sds.deleted_at is None

    assert sds.status_id == create_sds_second_check_done.status_id

    if sds.sds_products[0].sds_section2_label is None:
        raise Exception("sds_section2_label is None")
    assert (
        sds.sds_products[0].sds_section2_label.bomb
        == create_sds_second_check_done.sds_products[0].sds_section2_label.bomb
    )
    assert (
        sds.sds_products[0].sds_section2_label.fire
        == create_sds_second_check_done.sds_products[0].sds_section2_label.fire
    )
    assert (
        sds.sds_products[0].sds_section2_label.fire_circle
        == create_sds_second_check_done.sds_products[
            0
        ].sds_section2_label.fire_circle
    )
    assert (
        sds.sds_products[0].sds_section2_label.gas
        == create_sds_second_check_done.sds_products[0].sds_section2_label.gas
    )
    assert (
        sds.sds_products[0].sds_section2_label.corrosion
        == create_sds_second_check_done.sds_products[
            0
        ].sds_section2_label.corrosion
    )
    assert (
        sds.sds_products[0].sds_section2_label.toxic
        == create_sds_second_check_done.sds_products[0].sds_section2_label.toxic
    )
    assert (
        sds.sds_products[0].sds_section2_label.exclamation
        == create_sds_second_check_done.sds_products[
            0
        ].sds_section2_label.exclamation
    )
    assert (
        sds.sds_products[0].sds_section2_label.health
        == create_sds_second_check_done.sds_products[
            0
        ].sds_section2_label.health
    )
    assert (
        sds.sds_products[0].sds_section2_label.environment
        == create_sds_second_check_done.sds_products[
            0
        ].sds_section2_label.environment
    )
    assert (
        sds.sds_products[0].sds_section2_label.signal_words
        == create_sds_second_check_done.sds_products[
            0
        ].sds_section2_label.signal_words
    )

    sds.sds_products[0].sds_section2_list.sort(key=lambda x: x.item_id)
    for j, section2 in enumerate(sds.sds_products[0].sds_section2_list):
        assert section2.item_id == Section2GHSItemId.EXPLOSIVES + 1000 * j
        assert section2.category_id == Section2GHSCategoryId.EXPLOSIVES_UNSTABLE_EXPLOSIVE + 1000 * j

    assert len(sds.sds_section8_list) == 1

    assert len(sds.sds_products) == 1
    for j, product in enumerate(sds.sds_products):
        assert len(product.sds_section1_importers) == 1
        assert len(product.sds_section1_manufacturers) == 1
        assert len(product.sds_section3.material_list) == 1
        for k, material in enumerate(product.sds_section3.material_list):
            assert len(material.cas_list) == 1

        assert len(product.sds_section8_acgih_list) == 1
        assert len(product.sds_section8_jsoh_list) == 1
        assert len(product.sds_section8_dnel_dmel_list) == 1
        assert len(product.sds_section9_list) == 2
        assert len(product.sds_section9_flash_point_list) == 3
        assert len(product.sds_section9_boiling_point_list) == 3

    assert (
        sds.sds_section14.un_number
        == create_sds_second_check_done.sds_section14.un_number
    )

    assert len(sds.same_name_sds_info) > 0

    for same_sds in sds.same_name_sds_info:
        assert same_sds["uuid"] == create_sds_same_company_different_uuid.uuid
        assert same_sds["revised_at"] is not None
        assert same_sds["name"] == create_sds_same_company_different_uuid.name

    filtered_sds_list = db.query(Sds).join(SdsProduct).join(SdsSection1Manufacturer).filter(
        Sds.company_id == create_sds_second_check_done.company_id,
        Sds.uuid != create_sds_second_check_done.uuid,
        Sds.deleted_at.is_(None),
        SdsSection1Manufacturer.name == create_sds_second_check_done.sds_products[0].sds_section1_manufacturers[0].name,
        SdsProduct.name == create_sds_second_check_done.sds_products[0].name
    ).all()

    assert len(filtered_sds_list) == len(sds.same_name_sds_info)


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone(timedelta(hours=9))))
def test_delete_company_sds(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_sdses_assort_done,
    teardown,
) -> None:
    JST = timezone(timedelta(hours=+9), 'JST')
    crud.sds.delete_company_sdses(
        db=db,
        company_id=create_company.uuid,
        deleted_at=datetime.now(JST),
    )
    db.commit()

    query = db.query(Sds).filter(Sds.company_id == create_company.uuid)
    query = query.options(subqueryload(Sds.sds_products))
    query = query.options(
        subqueryload(Sds.sds_products, SdsProduct.sds_section1_importers,)
    ).options(
        subqueryload(Sds.sds_products, SdsProduct.sds_section1_manufacturers,)
    )
    query = (
        query
        .options(subqueryload(Sds.sds_products, SdsProduct.sds_section2_label))
        .options(
            subqueryload(Sds.sds_products, SdsProduct.sds_section2_list).options(
                subqueryload(SdsSection2.sds_section2_hazard_list)
            )
        )
    )
    query = query.options(
        subqueryload(Sds.sds_products, SdsProduct.sds_section3).options(
            subqueryload(SdsSection3.material_list).options(
                subqueryload(SdsSection3Material.cas_list)
            ),
            subqueryload(SdsSection3.impurity_list).options(
                subqueryload(SdsSection3ImpurityMaterial.cas_list)
            )
        )
    )
    query = query.options(subqueryload(Sds.sds_section8_list))
    query = query.options(
        subqueryload(
            Sds.sds_products, SdsProduct.sds_section8_acgih_list
        ).options(
            subqueryload(SdsSection8ACGIH.material_list).options(
                subqueryload(SdsSection8ACGIHMaterial.cas_list)
            )
        )
    )
    query = query.options(
        subqueryload(
            Sds.sds_products, SdsProduct.sds_section8_jsoh_list
        ).options(
            subqueryload(SdsSection8JSOH.material_list).options(
                subqueryload(SdsSection8JSOHMaterial.cas_list)
            )
        )
    )
    query = query.options(
        subqueryload(
            Sds.sds_products, SdsProduct.sds_section8_dnel_dmel_list
        ).options(
            subqueryload(SdsSection8DNELDMEL.material_list).options(
                subqueryload(SdsSection8DNELDMELMaterial.cas_list)
            )
        )
    )
    query = query.options(
        subqueryload(Sds.sds_products, SdsProduct.sds_section9_list)
    ).options(
        subqueryload(Sds.sds_products,
                     SdsProduct.sds_section9_flash_point_list)
    ).options(
        subqueryload(Sds.sds_products,
                     SdsProduct.sds_section9_boiling_point_list)
    )
    query = query.options(subqueryload(Sds.sds_section14))
    query = query.options(
        subqueryload(Sds.sds_products, SdsProduct.sds_section15_list).options(
            subqueryload(SdsSection15.material_list).options(
                subqueryload(SdsSection15Material.cas_list)
            )
        )
    )
    sdses = query.all()
    for sds in sdses:
        assert sds.deleted_at is not None
        assert sds.sds_section14.deleted_at is not None
        for section8 in sds.sds_section8_list:
            assert section8.deleted_at is not None
        for product in sds.sds_products:
            assert product.deleted_at is not None
            assert product.sds_section2_label.deleted_at is not None
            for section2 in product.sds_section2_list:
                assert section2.deleted_at is not None
            for section1 in product.sds_section1_importers:
                assert section1.deleted_at is not None
            for section1 in product.sds_section1_manufacturers:
                assert section1.deleted_at is not None

            assert product.sds_section3.deleted_at is not None

            for material in product.sds_section3.material_list:
                assert material.deleted_at is not None
                for cas in material.cas_list:
                    assert cas.deleted_at is not None
            for section8_acgih in product.sds_section8_acgih_list:
                assert section8_acgih.deleted_at is not None
                for material in section8_acgih.material_list:
                    assert material.deleted_at is not None
                    for cas in material.cas_list:
                        assert cas.deleted_at is not None
            for section8_jsoh in product.sds_section8_jsoh_list:
                assert section8_jsoh.deleted_at is not None
                for material in section8_jsoh.material_list:
                    assert material.deleted_at is not None
                    for cas in material.cas_list:
                        assert cas.deleted_at is not None
            for section8_dnel_dmel in product.sds_section8_dnel_dmel_list:
                assert section8_dnel_dmel.deleted_at is not None
                for material in section8_dnel_dmel.material_list:
                    assert material.deleted_at is not None
                    for cas in material.cas_list:
                        assert cas.deleted_at is not None
            for section9 in product.sds_section9_list:
                assert section9.deleted_at is not None
                for flash_point in section9.flash_point_list:
                    assert flash_point.deleted_at is not None
                for boiling_point in section9.boiling_point_list:
                    assert boiling_point.deleted_at is not None
            for section15 in product.sds_section15_list:
                assert section15.deleted_at is not None
                for material in section15.material_list:
                    assert material.deleted_at is not None
                    for cas in material.cas_list:
                        assert cas.deleted_at is not None


def test_get_by_hash(db: Session, client: TestClient):
    # Arrange: create an SDS with a known hash_value
    company = create_company_v2(db, name=str(uuid.uuid4()))
    email = f"{uuid.uuid4()}@{uuid.uuid4()}.com"
    user_obj = create_user_v2(client, db, company_id=company.uuid, user_id=str(uuid.uuid4()), email=email)
    user = user_obj["user"]
    sds_uuid = str(uuid.uuid4())
    hash_value = "testhash1234567890abcdef"
    sds = Sds(
        uuid=sds_uuid,
        company_id=company.uuid,
        name="Test SDS",
        replaced_name="Test SDS",
        timestamp=1234567890,
        created_by=user.uuid,
        updated_by=user.uuid,
        published_at=None,
        revised_at=None,
        status_id=StatusId.SECOND_CHECK_DONE,
        note="test note",
        admin_note="admin note",
        hash_value=hash_value,
    )
    db.add(sds)
    db.commit()
    db.refresh(sds)
    
    # Act: retrieve by hash
    found = crud.sds.get_by_hash(db, hash_value=hash_value)
    
    # Assert: correct SDS is returned
    assert found is not None
    assert found.hash_value == hash_value
    assert found.uuid == sds_uuid


def test_create_sds_with_hash_value(db: Session, client: TestClient):
    """Test that hash_value is saved correctly when using crud.sds.create, and works with/without hash_value."""
    company = create_company_v2(db, name=str(uuid.uuid4()))
    email = f"{uuid.uuid4()}@{uuid.uuid4()}.com"
    user_obj = create_user_v2(client, db, company_id=company.uuid, user_id=str(uuid.uuid4()), email=email)
    user = user_obj["user"]
    company_id = company.uuid
    sds_id = str(uuid.uuid4())
    sds_product_id = 1
    valid_status_id = StatusId.SECOND_CHECK_DONE
    # With hash_value
    hash_val = "test_hash_single_12345"
    sds_in = SdsCreate(
        uuid=sds_id,
        company_id=company_id,
        created_by=user.uuid,
        name="SDS with hash",
        replaced_name="sds_hash",
        timestamp=int(time.time()),
        status_id=valid_status_id,
        note="test note",
        admin_note="test admin note",
        hash_value=hash_val,
        sds_products=[
            SdsProductCreate(
                sds_id=sds_id,
                name="Test Product",
                sds_section1_manufacturers=[
                    SdsSection1ManufacturerCreate(
                        sds_id=sds_id,
                        name="Manufacturer",
                        address="123 St",
                        department="",
                        phone="555-0000",
                        email="m@example.com"
                    )
                ],
                sds_section1_importers=[],
                sds_section2_label=SdsSection2LabelCreate(
                    sds_id=sds_id,
                    bomb=False,
                    fire=False,
                    fire_circle=False,
                    gas=False,
                    toxic=False,
                    corrosion=False,
                    exclamation=False,
                    health=False,
                    environment=False,
                    signal_words="Warning"
                ),
                sds_section2_list=[
                    SdsSection2Create(
                        id=1,
                        sds_id=sds_id,
                        sds_product_id=sds_product_id,
                        item_id=Section2GHSItemId.FLAMMABLE_LIQUIDS,
                        category_id=Section2GHSCategoryId.FLAMMABLE_LIQUIDS_CATEGORY_1,
                        sds_section2_hazard_list=[]
                    )
                ],
                sds_section3=SdsSection3Create(
                    sds_id=sds_id,
                    composition_id=0,
                    synonyms=[],
                    aliases=[],
                    chemical_properties=[],
                    material_list=[
                        SdsSection3MaterialCreate(
                            sds_id=sds_id,
                            material_name="Water",
                            concentration="100",
                            encs_number="encs-1",
                            ishl_number="ishl-1",
                            is_stated=True,
                            concentration_inequality_sign=0,
                            concentration_unit="%",
                            concentration_min=99.0,
                            concentration_max=100.0,
                            cas_list=[
                                SdsSection3CasCreate(
                                    sds_id=sds_id,
                                    cas_number="7732-18-5"
                                )
                            ]
                        )
                    ]
                ),
                sds_section8_acgih_list=[],
                sds_section8_dnel_dmel_list=[],
                sds_section8_jsoh_list=[],
                sds_section9_list=[],
                sds_section9_flash_point_list=[],
                sds_section9_boiling_point_list=[],
                sds_section15_list=[]
            )
        ],
        sds_section8_list=[SdsSection8Create(sds_id=sds_id, skin_protection="Required")],
        sds_section14=SdsSection14Create(sds_id=sds_id, un_number="UN1234")
    )
    sds = crud.sds.create(db=db, obj_in=sds_in)
    db.commit()
    db.refresh(sds)
    assert sds.hash_value == hash_val
    # Without hash_value
    sds_in_no_hash = SdsCreate(
        uuid=str(uuid.uuid4()),
        company_id=company_id,
        created_by=user.uuid,
        name="SDS without hash",
        replaced_name="sds_no_hash",
        timestamp=int(time.time()),
        status_id=valid_status_id,
        note="test note",
        admin_note="test admin note",
        sds_products=[
            SdsProductCreate(
                sds_id=sds_id,
                name="Test Product",
                sds_section1_manufacturers=[
                    SdsSection1ManufacturerCreate(
                        sds_id=sds_id,
                        name="Manufacturer",
                        address="123 St",
                        department="",
                        phone="555-0000",
                        email="m@example.com"
                    )
                ],
                sds_section1_importers=[],
                sds_section2_label=SdsSection2LabelCreate(
                    sds_id=sds_id,
                    bomb=False,
                    fire=False,
                    fire_circle=False,
                    gas=False,
                    toxic=False,
                    corrosion=False,
                    exclamation=False,
                    health=False,
                    environment=False,
                    signal_words="Warning"
                ),
                sds_section2_list=[
                    SdsSection2Create(
                        id=2,
                        sds_id=sds_id,
                        sds_product_id=sds_product_id,
                        item_id=Section2GHSItemId.FLAMMABLE_LIQUIDS,
                        category_id=Section2GHSCategoryId.FLAMMABLE_LIQUIDS_CATEGORY_1,
                        sds_section2_hazard_list=[]
                    )
                ],
                sds_section3=SdsSection3Create(
                    sds_id=sds_id,
                    composition_id=0,
                    synonyms=[],
                    aliases=[],
                    chemical_properties=[],
                    material_list=[
                        SdsSection3MaterialCreate(
                            sds_id=sds_id,
                            material_name="Ethanol",
                            concentration="100",
                            encs_number="encs-2",
                            ishl_number="ishl-2",
                            is_stated=True,
                            concentration_inequality_sign=0,
                            concentration_unit="%",
                            concentration_min=99.0,
                            concentration_max=100.0,
                            cas_list=[
                                SdsSection3CasCreate(
                                    sds_id=sds_id,
                                    cas_number="64-17-5"
                                )
                            ]
                        )
                    ]
                ),
                sds_section8_acgih_list=[],
                sds_section8_dnel_dmel_list=[],
                sds_section8_jsoh_list=[],
                sds_section9_list=[],
                sds_section9_flash_point_list=[],
                sds_section9_boiling_point_list=[],
                sds_section15_list=[]
            )
        ],
        sds_section8_list=[SdsSection8Create(sds_id=sds_id, skin_protection="Required")],
        sds_section14=SdsSection14Create(sds_id=sds_id, un_number="UN5678")
    )
    sds_no_hash = crud.sds.create(db=db, obj_in=sds_in_no_hash)
    db.commit()
    db.refresh(sds_no_hash)
    assert sds_no_hash.hash_value is None


def test_create_bulk_sds_with_hash_value(db: Session, client: TestClient):
    """Test that hash_value is saved correctly when using create_bulk (multiple SDSes), and works with/without hash_value."""
    company = create_company_v2(db, name=str(uuid.uuid4()))
    email = f"{uuid.uuid4()}@{uuid.uuid4()}.com"
    user_obj = create_user_v2(client, db, company_id=company.uuid, user_id=str(uuid.uuid4()), email=email)
    user = user_obj["user"]
    company_id = company.uuid
    valid_status_id = StatusId.SECOND_CHECK_DONE
    hash_val1 = "test_hash_bulk_111"
    hash_val2 = "test_hash_bulk_222"
    sds_id1 = str(uuid.uuid4())
    sds_id2 = str(uuid.uuid4())
    sds_id3 = str(uuid.uuid4())
    sds_product_id = 1
    sds_data1 = SdsCreate(
        uuid=sds_id1,
        company_id=company_id,
        created_by=user.uuid,
        name="Bulk SDS 1",
        replaced_name="bulk1",
        timestamp=int(time.time()),
        status_id=valid_status_id,
        note="test note",
        admin_note="test admin note",
        hash_value=hash_val1,
        sds_products=[
            SdsProductCreate(
                sds_id=sds_id1,
                name="Bulk Product 1",
                sds_section1_manufacturers=[
                    SdsSection1ManufacturerCreate(
                        sds_id=sds_id1,
                        name="Manufacturer1",
                        address="123 St",
                        department="",
                        phone="555-0000",
                        email="m1@example.com"
                    )
                ],
                sds_section1_importers=[],
                sds_section2_label=SdsSection2LabelCreate(
                    sds_id=sds_id1,
                    bomb=False,
                    fire=False,
                    fire_circle=False,
                    gas=False,
                    toxic=False,
                    corrosion=False,
                    exclamation=False,
                    health=False,
                    environment=False,
                    signal_words="Warning"
                ),
                sds_section2_list=[
                    SdsSection2Create(
                        id=1,
                        sds_id=sds_id1,
                        sds_product_id=sds_product_id,
                        item_id=Section2GHSItemId.FLAMMABLE_LIQUIDS,
                        category_id=Section2GHSCategoryId.FLAMMABLE_LIQUIDS_CATEGORY_1,
                        sds_section2_hazard_list=[]
                    )
                ],
                sds_section3=SdsSection3Create(
                    sds_id=sds_id1,
                    composition_id=0,
                    synonyms=[],
                    aliases=[],
                    chemical_properties=[],
                    material_list=[
                        SdsSection3MaterialCreate(
                            sds_id=sds_id1,
                            material_name="Water",
                            concentration="100",
                            encs_number="encs-1",
                            ishl_number="ishl-1",
                            is_stated=True,
                            concentration_inequality_sign=0,
                            concentration_unit="%",
                            concentration_min=99.0,
                            concentration_max=100.0,
                            cas_list=[
                                SdsSection3CasCreate(
                                    sds_id=sds_id1,
                                    cas_number="7732-18-5"
                                )
                            ]
                        )
                    ]
                ),
                sds_section8_acgih_list=[],
                sds_section8_dnel_dmel_list=[],
                sds_section8_jsoh_list=[],
                sds_section9_list=[],
                sds_section9_flash_point_list=[],
                sds_section9_boiling_point_list=[],
                sds_section15_list=[]
            )
        ],
        sds_section8_list=[SdsSection8Create(sds_id=sds_id1, skin_protection="Required")],
        sds_section14=SdsSection14Create(sds_id=sds_id1, un_number="UN1111")
    )
    sds_data2 = SdsCreate(
        uuid=sds_id2,
        company_id=company_id,
        created_by=user.uuid,
        name="Bulk SDS 2",
        replaced_name="bulk2",
        timestamp=int(time.time()),
        status_id=valid_status_id,
        note="test note",
        admin_note="test admin note",
        hash_value=hash_val2,
        sds_products=[
            SdsProductCreate(
                sds_id=sds_id2,
                name="Bulk Product 2",
                sds_section1_manufacturers=[
                    SdsSection1ManufacturerCreate(
                        sds_id=sds_id2,
                        name="Manufacturer2",
                        address="456 Ave",
                        department="",
                        phone="555-1111",
                        email="m2@example.com"
                    )
                ],
                sds_section1_importers=[],
                sds_section2_label=SdsSection2LabelCreate(
                    sds_id=sds_id2,
                    bomb=False,
                    fire=False,
                    fire_circle=False,
                    gas=False,
                    toxic=False,
                    corrosion=False,
                    exclamation=False,
                    health=False,
                    environment=False,
                    signal_words="Warning"
                ),
                sds_section2_list=[
                    SdsSection2Create(
                        id=2,
                        sds_id=sds_id2,
                        sds_product_id=sds_product_id,
                        item_id=Section2GHSItemId.FLAMMABLE_LIQUIDS,
                        category_id=Section2GHSCategoryId.FLAMMABLE_LIQUIDS_CATEGORY_1,
                        sds_section2_hazard_list=[]
                    )
                ],
                sds_section3=SdsSection3Create(
                    sds_id=sds_id2,
                    composition_id=0,
                    synonyms=[],
                    aliases=[],
                    chemical_properties=[],
                    material_list=[
                        SdsSection3MaterialCreate(
                            sds_id=sds_id2,
                            material_name="Ethanol",
                            concentration="100",
                            encs_number="encs-2",
                            ishl_number="ishl-2",
                            is_stated=True,
                            concentration_inequality_sign=0,
                            concentration_unit="%",
                            concentration_min=99.0,
                            concentration_max=100.0,
                            cas_list=[
                                SdsSection3CasCreate(
                                    sds_id=sds_id2,
                                    cas_number="64-17-5"
                                )
                            ]
                        )
                    ]
                ),
                sds_section8_acgih_list=[],
                sds_section8_dnel_dmel_list=[],
                sds_section8_jsoh_list=[],
                sds_section9_list=[],
                sds_section9_flash_point_list=[],
                sds_section9_boiling_point_list=[],
                sds_section15_list=[]
            )
        ],
        sds_section8_list=[SdsSection8Create(sds_id=sds_id2, skin_protection="Required")],
        sds_section14=SdsSection14Create(sds_id=sds_id2, un_number="UN2222")
    )
    sds_data3 = SdsCreate(
        uuid=sds_id3,
        company_id=company_id,
        created_by=user.uuid,
        name="Bulk SDS 3",
        replaced_name="bulk3",
        timestamp=int(time.time()),
        status_id=valid_status_id,
        note="test note",
        admin_note="test admin note",
        sds_products=[
            SdsProductCreate(
                sds_id=sds_id3,
                name="Bulk Product 3",
                sds_section1_manufacturers=[
                    SdsSection1ManufacturerCreate(
                        sds_id=sds_id3,
                        name="Manufacturer3",
                        address="789 Blvd",
                        department="",
                        phone="555-2222",
                        email="m3@example.com"
                    )
                ],
                sds_section1_importers=[],
                sds_section2_label=SdsSection2LabelCreate(
                    sds_id=sds_id3,
                    bomb=False,
                    fire=False,
                    fire_circle=False,
                    gas=False,
                    toxic=False,
                    corrosion=False,
                    exclamation=False,
                    health=False,
                    environment=False,
                    signal_words="Warning"
                ),
                sds_section2_list=[
                    SdsSection2Create(
                        id=3,
                        sds_id=sds_id3,
                        sds_product_id=sds_product_id,
                        item_id=Section2GHSItemId.FLAMMABLE_LIQUIDS,
                        category_id=Section2GHSCategoryId.FLAMMABLE_LIQUIDS_CATEGORY_1,
                        sds_section2_hazard_list=[]
                    )
                ],
                sds_section3=SdsSection3Create(
                    sds_id=sds_id3,
                    composition_id=0,
                    synonyms=[],
                    aliases=[],
                    chemical_properties=[],
                    material_list=[
                        SdsSection3MaterialCreate(
                            sds_id=sds_id3,
                            material_name="Acetone",
                            concentration="100",
                            encs_number="encs-3",
                            ishl_number="ishl-3",
                            is_stated=True,
                            concentration_inequality_sign=0,
                            concentration_unit="%",
                            concentration_min=99.0,
                            concentration_max=100.0,
                            cas_list=[
                                SdsSection3CasCreate(
                                    sds_id=sds_id3,
                                    cas_number="67-64-1"
                                )
                            ]
                        )
                    ]
                ),
                sds_section8_acgih_list=[],
                sds_section8_dnel_dmel_list=[],
                sds_section8_jsoh_list=[],
                sds_section9_list=[],
                sds_section9_flash_point_list=[],
                sds_section9_boiling_point_list=[],
                sds_section15_list=[]
            )
        ],
        sds_section8_list=[SdsSection8Create(sds_id=sds_id3, skin_protection="Required")],
        sds_section14=SdsSection14Create(sds_id=sds_id3, un_number="UN3333")
    )
    sds_bulk = crud.sds.create_bulk(db=db, list_obj_in=[sds_data1, sds_data2, sds_data3])
    db.commit()
    for idx, (sds, expected_hash) in enumerate(zip(sds_bulk, [hash_val1, hash_val2, None])):
        db.refresh(sds)
        if expected_hash is not None:
            assert sds.hash_value == expected_hash
        else:
            assert sds.hash_value is None
