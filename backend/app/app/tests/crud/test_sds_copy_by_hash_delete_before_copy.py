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
from app.models.sds_section8 import SdsSection8
from app.models.sds_section14 import SdsSection14
from app.constant.enum import LanguageId, StatusId, PlanId, Section2GHSItemId, Section2GHSCategoryId, Section2GHSHazardId, RoleId
from app.tests.utils.company import create_user_v2
from fastapi.testclient import TestClient

TEMPERATURE_UNIT_ID = 100
INEQUALITY_SIGN_ID = 0


def test_deep_copy_deletes_existing_data(db: Session, client: TestClient):
    """Test that perform_deep_copy deletes existing data in target SDS before copying new data."""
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

    # Create user for testing
    user_info = create_user_v2(db=db, client=client, company_id=company_uuid, role_id=RoleId.USER_ADMIN)
    user = user_info["user"]

    # Create source SDS
    source_sds_uuid = str(uuid.uuid4())
    source_sds = Sds(
        uuid=source_sds_uuid,
        company_id=company_uuid,
        status_id=StatusId.SECOND_CHECK_DONE,
        name="Source SDS",
        created_by=user.uuid,
        updated_by=user.uuid,
        timestamp=int(time.time())
    )
    db.add(source_sds)
    
    # Create target SDS (which will have some initial data that should be replaced)
    target_sds_uuid = str(uuid.uuid4())
    target_sds = Sds(
        uuid=target_sds_uuid,
        company_id=company_uuid,
        status_id=StatusId.SECOND_CHECK_DONE,
        name="Target SDS",
        created_by=user.uuid,
        updated_by=user.uuid,
        timestamp=int(time.time())
    )
    db.add(target_sds)
    db.flush()

    # Add source products
    source_product1 = SdsProduct(
        id=1,
        sds_id=source_sds_uuid,
        name="Source Product 1"
    )
    source_product2 = SdsProduct(
        id=2,
        sds_id=source_sds_uuid,
        name="Source Product 2"
    )
    db.add(source_product1)
    db.add(source_product2)

    # Add target products (these should be deleted during copy)
    target_product1 = SdsProduct(
        id=101,
        sds_id=target_sds_uuid,
        name="Initial Target Product 1"
    )
    db.add(target_product1)

    # Add source product codes
    source_product_code1 = SdsProductCode(
        uuid=str(uuid.uuid4()),
        sds_id=source_sds_uuid,
        product_code="SRC-CODE-1"
    )
    source_product_code2 = SdsProductCode(
        uuid=str(uuid.uuid4()),
        sds_id=source_sds_uuid,
        product_code="SRC-CODE-2"
    )
    db.add(source_product_code1)
    db.add(source_product_code2)

    # Add target product codes (these should be deleted during copy)
    target_product_code1 = SdsProductCode(
        uuid=str(uuid.uuid4()),
        sds_id=target_sds_uuid,
        product_code="TGT-INITIAL-CODE"
    )
    db.add(target_product_code1)

    # Add source section8 data
    source_section8 = SdsSection8(
        sds_id=source_sds_uuid,
        skin_protection="Source skin protection"
    )
    db.add(source_section8)

    # Add target section8 data (this should be deleted during copy)
    target_section8 = SdsSection8(
        sds_id=target_sds_uuid,
        skin_protection="Initial target skin protection"
    )
    db.add(target_section8)

    # Add source section14 data
    source_section14 = SdsSection14(
        sds_id=source_sds_uuid,
        un_number="1234"
    )
    db.add(source_section14)

    # Add target section14 data (this should be deleted during copy)
    target_section14 = SdsSection14(
        sds_id=target_sds_uuid,
        un_number="9876"
    )
    db.add(target_section14)

    # Add source sds type
    source_sds_type = SdsType(
        sds_id=source_sds_uuid,
        language_id=LanguageId.EN,
        fee=100,
        is_embedded=True
    )
    db.add(source_sds_type)

    # Add target sds type (this should be deleted during copy)
    target_sds_type = SdsType(
        sds_id=target_sds_uuid,
        language_id=LanguageId.AF,
        fee=200,
        is_embedded=False
    )
    db.add(target_sds_type)

    db.commit()
    
    # Load relationships for source SDS 
    source_sds = db.query(Sds).filter(
        Sds.uuid == source_sds_uuid
    ).first()
    
    # Load relationships for target SDS
    target_sds = db.query(Sds).filter(
        Sds.uuid == target_sds_uuid
    ).first()

    db.refresh(source_sds)
    db.refresh(target_sds)

    # Verify initial data is as expected
    # Check initial products count
    target_products_before = db.query(SdsProduct).filter(SdsProduct.sds_id == target_sds_uuid, SdsProduct.deleted_at.is_(None)).all()
    assert len(target_products_before) == 1
    assert target_products_before[0].name == "Initial Target Product 1"

    # Check initial product codes count
    target_product_codes_before = db.query(SdsProductCode).filter(SdsProductCode.sds_id == target_sds_uuid).all()
    assert len(target_product_codes_before) == 1
    assert target_product_codes_before[0].product_code == "TGT-INITIAL-CODE"

    # Check initial section8 data
    target_section8_before = db.query(SdsSection8).filter(SdsSection8.sds_id == target_sds_uuid, SdsSection8.deleted_at.is_(None)).first()
    assert target_section8_before is not None
    assert target_section8_before.skin_protection == "Initial target skin protection"

    # Check initial section14 data
    target_section14_before = db.query(SdsSection14).filter(SdsSection14.sds_id == target_sds_uuid, SdsSection14.deleted_at.is_(None)).first() 
    assert target_section14_before is not None
    assert target_section14_before.un_number == "9876"

    # Check initial sds type data
    target_sds_type_before = db.query(SdsType).filter(SdsType.sds_id == target_sds_uuid, SdsType.deleted_at.is_(None)).first()
    assert target_sds_type_before is not None
    assert target_sds_type_before.language_id == LanguageId.AF
    assert target_sds_type_before.fee == 200
    assert target_sds_type_before.is_embedded == False

    # Now perform the deep copy that should delete existing data first
    crud.sds_copy_by_hash.perform_deep_copy(
        db=db,
        source_sds=source_sds,
        target_sds=target_sds,
        copy_products=True,
        copy_section8_base=True,
        copy_section14_data=True,
        copy_product_codes=True,
        copy_sds_type_data=True
    )
    db.commit()
    db.refresh(target_sds)

    # Verify products were replaced, not added to
    target_products_after = db.query(SdsProduct).filter(SdsProduct.sds_id == target_sds_uuid, SdsProduct.deleted_at.is_(None)).all()
    assert len(target_products_after) == 2  # Should match source count, not be 3 (1 existing + 2 new)
    target_product_names = [p.name for p in target_products_after]
    assert "Source Product 1" in target_product_names
    assert "Source Product 2" in target_product_names
    assert "Initial Target Product 1" not in target_product_names  # Should be deleted

    # Verify product codes were replaced, not added to
    target_product_codes_after = db.query(SdsProductCode).filter(SdsProductCode.sds_id == target_sds_uuid).all()
    assert len(target_product_codes_after) == 2  # Should match source count, not be 3 (1 existing + 2 new)
    target_product_code_values = [pc.product_code for pc in target_product_codes_after]
    assert "SRC-CODE-1" in target_product_code_values
    assert "SRC-CODE-2" in target_product_code_values
    assert "TGT-INITIAL-CODE" not in target_product_code_values  # Should be deleted

    # Verify section8 data was replaced
    target_section8_after = db.query(SdsSection8).filter(SdsSection8.sds_id == target_sds_uuid, SdsSection8.deleted_at.is_(None)).first()
    assert target_section8_after is not None
    assert target_section8_after.skin_protection == "Source skin protection"  # Should match source
    assert target_section8_after.skin_protection != "Initial target skin protection"  # Initial value should be gone

    # Verify section14 data was replaced
    target_section14_after = db.query(SdsSection14).filter(SdsSection14.sds_id == target_sds_uuid, SdsSection14.deleted_at.is_(None)).first() 
    assert target_section14_after is not None
    assert target_section14_after.un_number == "1234"  # Should match source
    assert target_section14_after.un_number != "9876"  # Initial value should be gone

    # Verify sds type data was replaced
    target_sds_type_after = db.query(SdsType).filter(SdsType.sds_id == target_sds_uuid, SdsType.deleted_at.is_(None)).first()
    assert target_sds_type_after is not None
    assert target_sds_type_after.language_id == LanguageId.EN
    assert target_sds_type_after.fee == 100
    assert target_sds_type_after.is_embedded == True
