import uuid
from typing import Dict, List

import pytest
from sqlalchemy.orm import Session

from app import crud, models, schemas
from app.api.api_v1.endpoints.general.company import get_hash_matches, perform_sds_deep_copy
from app.models.sds import Sds
from app.models.sds_product import SdsProduct
from app.models.sds_type import SdsType
from app.constant.enum import LanguageId


def test_get_hash_matches(db: Session):
    """Test the get_hash_matches function that finds SDS records matching hash values."""
    # Create test company
    company_uuid = str(uuid.uuid4())
    company = models.Company(
        uuid=company_uuid,
        name="Test Company",
        plan_id=2,
        status_id=1
    )
    db.add(company)
    db.flush()
    
    # Create a test SDS with a hash value
    sds_uuid1 = str(uuid.uuid4())
    test_hash = "test_hash_12345"
    sds1 = Sds(
        uuid=sds_uuid1,
        company_id=company_uuid,
        status_id=1,
        hash_value=test_hash
    )
    db.add(sds1)
    
    # Create another SDS with a different hash value
    sds_uuid2 = str(uuid.uuid4())
    sds2 = Sds(
        uuid=sds_uuid2,
        company_id=company_uuid,
        status_id=1,
        hash_value="different_hash"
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
    
    result = get_hash_matches(db, sds_list)
    
    # Check that we found one match with the correct hash
    assert len(result) == 1
    assert sds_list[0].sds_uuid in result
    assert result[sds_list[0].sds_uuid].hash_value == test_hash
    
    # Case 2: No hash value provided
    sds_list_no_hash = [MockSdsFileWithTag(str(uuid.uuid4()))]
    result_no_hash = get_hash_matches(db, sds_list_no_hash)
    
    # Check that no matches are found when no hash is provided
    assert len(result_no_hash) == 0
    
    # Clean up
    db.query(Sds).filter(Sds.uuid.in_([sds_uuid1, sds_uuid2])).delete(synchronize_session=False)
    db.query(models.Company).filter(models.Company.uuid == company_uuid).delete(synchronize_session=False)
    db.commit()


def test_perform_sds_deep_copy(db: Session):
    """Test the perform_sds_deep_copy function that copies SDS data between records."""
    # Create test company
    company_uuid = str(uuid.uuid4())
    company = models.Company(
        uuid=company_uuid,
        name="Test Company",
        plan_id=2,
        status_id=1
    )
    db.add(company)
    db.flush()
    
    # Create source SDS with products and language setting
    source_sds_uuid = str(uuid.uuid4())
    source_sds = Sds(
        uuid=source_sds_uuid,
        company_id=company_uuid,
        status_id=1
    )
    db.add(source_sds)
    db.flush()
    
    # Add SDS type with language setting to source SDS
    source_sds_type = SdsType(
        sds_id=source_sds_uuid,
        language_id=LanguageId.JA,
        fee=100,
        is_embedded=True
    )
    db.add(source_sds_type)
    db.flush()
    
    # Add products to source SDS
    source_product = SdsProduct(
        sds_id=source_sds_uuid,
        name="Test Product"
    )
    db.add(source_product)
    db.flush()
    
    # Create a manufacturer for source product
    manufacturer = models.SdsSection1Manufacturer(
        sds_id=source_sds_uuid,
        sds_product_id=source_product.id,
        name="Test Manufacturer",
        address="Test Address",
        phone="123-456-7890",
        email="test@example.com"
    )
    db.add(manufacturer)
    
    # Create an importer for source product
    importer = models.SdsSection1Importer(
        sds_id=source_sds_uuid,
        sds_product_id=source_product.id,
        name="Test Importer",
        address="Importer Address",
        phone="987-654-3210",
        email="importer@example.com"
    )
    db.add(importer)
    
    # Create section8 data (ACGIH)
    section8 = models.SdsSection8(
        sds_id=source_sds_uuid
    )
    db.add(section8)
    db.flush()
    
    # Create ACGIH data
    acgih = models.SdsSection8ACGIH(
        sds_id=source_sds_uuid,
        sds_product_id=source_product.id
    )
    db.add(acgih)
    db.flush()
    
    # Create ACGIH material
    acgih_material = models.SdsSection8ACGIHMaterial(
        sds_id=source_sds_uuid,
        sds_section8_acgih_id=acgih.id
    )
    db.add(acgih_material)
    db.flush()
    
    # Create ACGIH CAS
    acgih_cas = models.SdsSection8ACGIHCas(
        sds_id=source_sds_uuid,
        sds_section8_acgih_material_id=acgih_material.id,
        cas_number="12345-67-8"
    )
    db.add(acgih_cas)
    
    # Create JSOH data
    jsoh = models.SdsSection8JSOH(
        sds_id=source_sds_uuid,
        sds_product_id=source_product.id
    )
    db.add(jsoh)
    db.flush()
    
    # Create JSOH material
    jsoh_material = models.SdsSection8JSOHMaterial(
        sds_id=source_sds_uuid,
        sds_section8_jsoh_id=jsoh.id
    )
    db.add(jsoh_material)
    db.flush()
    
    # Create JSOH CAS
    jsoh_cas = models.SdsSection8JSOHCas(
        sds_id=source_sds_uuid,
        sds_section8_jsoh_material_id=jsoh_material.id,
        cas_number="87654-32-1"
    )
    db.add(jsoh_cas)
    
    # Create DNEL/DMEL data
    dnel = models.SdsSection8DNELDMEL(
        sds_id=source_sds_uuid,
        sds_product_id=source_product.id
    )
    db.add(dnel)
    db.flush()
    
    # Create DNEL material
    dnel_material = models.SdsSection8DNELDMELMaterial(
        sds_id=source_sds_uuid,
        sds_section8_dnel_dmel_id=dnel.id
    )
    db.add(dnel_material)
    db.flush()
    
    # Create DNEL CAS
    dnel_cas = models.SdsSection8DNELDMELCas(
        sds_id=source_sds_uuid,
        sds_section8_dnel_dmel_material_id=dnel_material.id,
        cas_number="11122-33-4"
    )
    db.add(dnel_cas)
    
    # Create Section2 data (hazards and labels)
    section2 = models.SdsSection2(
        sds_id=source_sds_uuid,
        sds_product_id=source_product.id,
        classification="Test Classification"
    )
    db.add(section2)
    db.flush()
    
    # Create Section2 hazard
    section2_hazard = models.SdsSection2Hazard(
        sds_id=source_sds_uuid,
        sds_section2_id=section2.id,
        hazard_statement_id=1,
        hazard_class_id=2,
        hazard_category_id=3
    )
    db.add(section2_hazard)
    
    # Create Section2 label
    section2_label = models.SdsSection2Label(
        sds_id=source_sds_uuid,
        sds_section2_id=section2.id,
        signal_word="Danger",
        pictogram_ids=[1, 2, 3],
        precautionary_statement_ids=[4, 5, 6]
    )
    db.add(section2_label)
    
    # Create Section3 data (materials)
    section3 = models.SdsSection3(
        sds_id=source_sds_uuid,
        sds_product_id=source_product.id
    )
    db.add(section3)
    db.flush()
    
    # Create Section3 material
    section3_material = models.SdsSection3Material(
        sds_id=source_sds_uuid,
        sds_section3_id=section3.id,
        name="Test Material",
        concentration_min=10.5,
        concentration_max=20.5,
        concentration_unit="%"
    )
    db.add(section3_material)
    db.flush()
    
    # Create Section3 CAS
    section3_cas = models.SdsSection3Cas(
        sds_id=source_sds_uuid,
        sds_section3_material_id=section3_material.id,
        cas_number="55566-77-8"
    )
    db.add(section3_cas)
    
    # Create Section9 data (physical properties)
    section9 = models.SdsSection9(
        sds_id=source_sds_uuid,
        boiling_point=100.5,
        flash_point=75.2,
        form="Liquid"
    )
    db.add(section9)
    
    # Create Section14 data (transport information)
    section14 = models.SdsSection14(
        sds_id=source_sds_uuid,
        un_no="UN1234",
        transport_name="Test Hazardous Material",
        hazard_class="Class 3",
        packing_group="II"
    )
    db.add(section14)
    
    # Create Section15 data (regulatory information)
    section15 = models.SdsSection15(
        sds_id=source_sds_uuid,
        sds_product_id=source_product.id,
        law_id=1,
        regulation1_id=2,
        applicable=True,
        text="Test regulation text"
    )
    db.add(section15)
    db.flush()
    
    # Create Section15 material
    section15_material = models.SdsSection15Material(
        sds_id=source_sds_uuid,
        sds_section15_id=section15.id,
        name="Test Material 15"
    )
    db.add(section15_material)
    db.flush()
    
    # Create Section15 CAS
    section15_cas = models.SdsSection15Cas(
        sds_id=source_sds_uuid,
        sds_section15_material_id=section15_material.id,
        cas_number="99988-77-6"
    )
    db.add(section15_cas)
    
    db.flush()
    
    # Create target SDS
    target_sds_uuid = str(uuid.uuid4())
    target_sds = Sds(
        uuid=target_sds_uuid,
        company_id=company_uuid,
        status_id=1
    )
    db.add(target_sds)
    db.commit()
    db.refresh(source_sds)
    db.refresh(target_sds)
    
    # Perform deep copy from source to target
    perform_sds_deep_copy(db=db, target_sds=target_sds, source_sds=source_sds)
    
    # Refresh target to get updated data
    db.refresh(target_sds)
    
    # Verify products were copied
    assert len(target_sds.sds_products) == 1
    assert target_sds.sds_products[0].name == "Test Product"
    
    # Verify manufacturers were copied
    assert len(target_sds.sds_products[0].sds_section1_manufacturers) == 1
    manufacturer = target_sds.sds_products[0].sds_section1_manufacturers[0]
    assert manufacturer.name == "Test Manufacturer"
    assert manufacturer.address == "Test Address"
    assert manufacturer.phone == "123-456-7890"
    assert manufacturer.email == "test@example.com"
    
    # Verify importers were copied
    assert len(target_sds.sds_products[0].sds_section1_importers) == 1
    importer = target_sds.sds_products[0].sds_section1_importers[0]
    assert importer.name == "Test Importer"
    assert importer.address == "Importer Address"
    assert importer.phone == "987-654-3210"
    assert importer.email == "importer@example.com"
    
    # Verify Section8 data was copied
    # Verify basic Section8 data
    section8 = db.query(models.SdsSection8).filter(models.SdsSection8.sds_id == target_sds_uuid).first()
    assert section8 is not None
    
    # Verify Section2 data was copied
    section2_list = db.query(models.SdsSection2).filter(
        models.SdsSection2.sds_id == target_sds_uuid
    ).all()
    assert len(section2_list) == 1
    assert section2_list[0].classification == "Test Classification"
    
    # Verify Section2 hazards were copied
    hazard_list = db.query(models.SdsSection2Hazard).filter(
        models.SdsSection2Hazard.sds_id == target_sds_uuid
    ).all()
    assert len(hazard_list) == 1
    assert hazard_list[0].hazard_statement_id == 1
    assert hazard_list[0].hazard_class_id == 2
    assert hazard_list[0].hazard_category_id == 3
    
    # Verify Section2 labels were copied
    label_list = db.query(models.SdsSection2Label).filter(
        models.SdsSection2Label.sds_id == target_sds_uuid
    ).all()
    assert len(label_list) == 1
    assert label_list[0].signal_word == "Danger"
    assert label_list[0].pictogram_ids == [1, 2, 3]
    assert label_list[0].precautionary_statement_ids == [4, 5, 6]
    
    # Verify Section3 data was copied
    section3_list = db.query(models.SdsSection3).filter(
        models.SdsSection3.sds_id == target_sds_uuid
    ).all()
    assert len(section3_list) == 1
    
    # Verify Section3 materials were copied
    section3_material_list = db.query(models.SdsSection3Material).filter(
        models.SdsSection3Material.sds_id == target_sds_uuid
    ).all()
    assert len(section3_material_list) == 1
    assert section3_material_list[0].name == "Test Material"
    assert section3_material_list[0].concentration_min == 10.5
    assert section3_material_list[0].concentration_max == 20.5
    assert section3_material_list[0].concentration_unit == "%"
    
    # Verify Section3 CAS numbers were copied
    section3_cas_list = db.query(models.SdsSection3Cas).filter(
        models.SdsSection3Cas.sds_id == target_sds_uuid
    ).all()
    assert len(section3_cas_list) == 1
    assert section3_cas_list[0].cas_number == "55566-77-8"
    
    # Verify ACGIH data was copied
    acgih_list = target_sds.sds_products[0].sds_section8_acgih_list
    assert len(acgih_list) == 1
    
    # Verify ACGIH materials were copied
    assert len(acgih_list[0].material_list) == 1
    
    # Verify ACGIH CAS numbers were copied
    assert len(acgih_list[0].material_list[0].cas_list) == 1
    assert acgih_list[0].material_list[0].cas_list[0].cas_number == "12345-67-8"
    
    # Verify JSOH data was copied
    jsoh_list = target_sds.sds_products[0].sds_section8_jsoh_list
    assert len(jsoh_list) == 1
    
    # Verify JSOH materials were copied
    assert len(jsoh_list[0].material_list) == 1
    
    # Verify JSOH CAS numbers were copied
    assert len(jsoh_list[0].material_list[0].cas_list) == 1
    assert jsoh_list[0].material_list[0].cas_list[0].cas_number == "87654-32-1"
    
    # Verify DNEL/DMEL data was copied
    dnel_list = target_sds.sds_products[0].sds_section8_dnel_dmel_list
    assert len(dnel_list) == 1
    
    # Verify DNEL/DMEL materials were copied
    assert len(dnel_list[0].material_list) == 1
    
    # Verify DNEL/DMEL CAS numbers were copied
    assert len(dnel_list[0].material_list[0].cas_list) == 1
    assert dnel_list[0].material_list[0].cas_list[0].cas_number == "11122-33-4"
    
    # Verify Section9 data was copied
    section9 = db.query(models.SdsSection9).filter(models.SdsSection9.sds_id == target_sds_uuid).first()
    assert section9 is not None
    assert section9.boiling_point == 100.5
    assert section9.flash_point == 75.2
    assert section9.form == "Liquid"
    
    # Verify Section14 data was copied
    section14 = db.query(models.SdsSection14).filter(models.SdsSection14.sds_id == target_sds_uuid).first()
    assert section14 is not None
    assert section14.un_no == "UN1234"
    assert section14.transport_name == "Test Hazardous Material"
    assert section14.hazard_class == "Class 3"
    assert section14.packing_group == "II"
    
    # Verify Section15 data was copied
    section15_list = db.query(models.SdsSection15).filter(
        models.SdsSection15.sds_id == target_sds_uuid
    ).all()
    assert len(section15_list) == 1
    assert section15_list[0].applicable is True
    assert section15_list[0].text == "Test regulation text"
    
    # Verify Section15 materials were copied
    section15_material_list = db.query(models.SdsSection15Material).filter(
        models.SdsSection15Material.sds_id == target_sds_uuid
    ).all()
    assert len(section15_material_list) == 1
    assert section15_material_list[0].name == "Test Material 15"
    
    # Verify Section15 CAS numbers were copied
    section15_cas_list = db.query(models.SdsSection15Cas).filter(
        models.SdsSection15Cas.sds_id == target_sds_uuid
    ).all()
    assert len(section15_cas_list) == 1
    assert section15_cas_list[0].cas_number == "99988-77-6"
    
    # Verify SDS type and language settings were copied
    assert target_sds.sds_type is not None
    assert target_sds.sds_type.language_id == LanguageId.JA
    assert target_sds.sds_type.fee == 100
    assert target_sds.sds_type.is_embedded is True
    
    # Clean up
    # Section15 CAS
    db.query(models.SdsSection15Cas).filter(
        models.SdsSection15Cas.sds_id.in_([source_sds_uuid, target_sds_uuid])
    ).delete(synchronize_session=False)
    
    # Section15 Material
    db.query(models.SdsSection15Material).filter(
        models.SdsSection15Material.sds_id.in_([source_sds_uuid, target_sds_uuid])
    ).delete(synchronize_session=False)
    
    # Section15
    db.query(models.SdsSection15).filter(
        models.SdsSection15.sds_id.in_([source_sds_uuid, target_sds_uuid])
    ).delete(synchronize_session=False)
    
    # Section3 CAS
    db.query(models.SdsSection3Cas).filter(
        models.SdsSection3Cas.sds_id.in_([source_sds_uuid, target_sds_uuid])
    ).delete(synchronize_session=False)
    
    # Section3 Material
    db.query(models.SdsSection3Material).filter(
        models.SdsSection3Material.sds_id.in_([source_sds_uuid, target_sds_uuid])
    ).delete(synchronize_session=False)
    
    # Section3
    db.query(models.SdsSection3).filter(
        models.SdsSection3.sds_id.in_([source_sds_uuid, target_sds_uuid])
    ).delete(synchronize_session=False)
    
    # Section2 Label
    db.query(models.SdsSection2Label).filter(
        models.SdsSection2Label.sds_id.in_([source_sds_uuid, target_sds_uuid])
    ).delete(synchronize_session=False)
    
    # Section2 Hazard
    db.query(models.SdsSection2Hazard).filter(
        models.SdsSection2Hazard.sds_id.in_([source_sds_uuid, target_sds_uuid])
    ).delete(synchronize_session=False)
    
    # Section2
    db.query(models.SdsSection2).filter(
        models.SdsSection2.sds_id.in_([source_sds_uuid, target_sds_uuid])
    ).delete(synchronize_session=False)
    
    # Section14
    db.query(models.SdsSection14).filter(
        models.SdsSection14.sds_id.in_([source_sds_uuid, target_sds_uuid])
    ).delete(synchronize_session=False)
    
    # Section9
    db.query(models.SdsSection9).filter(
        models.SdsSection9.sds_id.in_([source_sds_uuid, target_sds_uuid])
    ).delete(synchronize_session=False)
    
    # DNEL CAS
    db.query(models.SdsSection8DNELDMELCas).filter(
        models.SdsSection8DNELDMELCas.sds_id.in_([source_sds_uuid, target_sds_uuid])
    ).delete(synchronize_session=False)
    
    # DNEL Material
    db.query(models.SdsSection8DNELDMELMaterial).filter(
        models.SdsSection8DNELDMELMaterial.sds_id.in_([source_sds_uuid, target_sds_uuid])
    ).delete(synchronize_session=False)
    
    # DNEL
    db.query(models.SdsSection8DNELDMEL).filter(
        models.SdsSection8DNELDMEL.sds_id.in_([source_sds_uuid, target_sds_uuid])
    ).delete(synchronize_session=False)
    
    # JSOH CAS
    db.query(models.SdsSection8JSOHCas).filter(
        models.SdsSection8JSOHCas.sds_id.in_([source_sds_uuid, target_sds_uuid])
    ).delete(synchronize_session=False)
    
    # JSOH Material
    db.query(models.SdsSection8JSOHMaterial).filter(
        models.SdsSection8JSOHMaterial.sds_id.in_([source_sds_uuid, target_sds_uuid])
    ).delete(synchronize_session=False)
    
    # JSOH
    db.query(models.SdsSection8JSOH).filter(
        models.SdsSection8JSOH.sds_id.in_([source_sds_uuid, target_sds_uuid])
    ).delete(synchronize_session=False)
    
    # ACGIH CAS
    db.query(models.SdsSection8ACGIHCas).filter(
        models.SdsSection8ACGIHCas.sds_id.in_([source_sds_uuid, target_sds_uuid])
    ).delete(synchronize_session=False)
    
    # ACGIH Material
    db.query(models.SdsSection8ACGIHMaterial).filter(
        models.SdsSection8ACGIHMaterial.sds_id.in_([source_sds_uuid, target_sds_uuid])
    ).delete(synchronize_session=False)
    
    # ACGIH
    db.query(models.SdsSection8ACGIH).filter(
        models.SdsSection8ACGIH.sds_id.in_([source_sds_uuid, target_sds_uuid])
    ).delete(synchronize_session=False)
    
    # Section8
    db.query(models.SdsSection8).filter(
        models.SdsSection8.sds_id.in_([source_sds_uuid, target_sds_uuid])
    ).delete(synchronize_session=False)
    
    # SdsSection1Importer
    db.query(models.SdsSection1Importer).filter(
        models.SdsSection1Importer.sds_id.in_([source_sds_uuid, target_sds_uuid])
    ).delete(synchronize_session=False)
    
    # SdsSection1Manufacturer
    db.query(models.SdsSection1Manufacturer).filter(
        models.SdsSection1Manufacturer.sds_id.in_([source_sds_uuid, target_sds_uuid])
    ).delete(synchronize_session=False)
    
    # SdsProduct
    db.query(SdsProduct).filter(
        SdsProduct.sds_id.in_([source_sds_uuid, target_sds_uuid])
    ).delete(synchronize_session=False)
    
    # SdsType
    db.query(SdsType).filter(
        SdsType.sds_id.in_([source_sds_uuid, target_sds_uuid])
    ).delete(synchronize_session=False)
    
    # Sds
    db.query(Sds).filter(
        Sds.uuid.in_([source_sds_uuid, target_sds_uuid])
    ).delete(synchronize_session=False)
    
    # Company
    db.query(models.Company).filter(
        models.Company.uuid == company_uuid
    ).delete(synchronize_session=False)
    
    db.commit()
