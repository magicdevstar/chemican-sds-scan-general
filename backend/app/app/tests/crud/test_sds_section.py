from app import crud, schemas
from app.constant.enum import Section2GHSItemId

from sqlalchemy.orm import Session


def test_create_sds_products(
    db: Session,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_second_check_done,
    teardown,
) -> None:
    crud.sds_section.create_sds_products(
        db=db,
        list_obj_in=[schemas.SdsProductCreate(
            sds_id=create_sds_second_check_done.uuid,
            name="test",
            sds_section2_label=schemas.SdsSection2LabelCreate(
                sds_id=create_sds_second_check_done.uuid,
                sds_product_id=0,
                id=0,
                bomb=True,
                fire=True,
                fire_circle=True,
                gas=True,
                toxic=True,
                corrosion=True,
                exclamation=True,
                health=True,
                environment=True,
                signal_words="",
                deleted_at=None,
            ),
            sds_section2_list=[
                schemas.sds_section2.SdsSection2Create(
                    id=0,
                    sds_id=create_sds_second_check_done.uuid,
                    sds_product_id=0,
                    deleted_at=None,
                    item_id=item_id,
                    category_id=1000000 + item_id,
                    sds_section2_hazard_list=[],
                )
                for item_id in Section2GHSItemId
            ],
            sds_section3=schemas.SdsSection3Create(
                id=0,
                sds_id=create_sds_second_check_done.uuid,
                sds_product_id=0,
                composition_id=100,
                synonyms=[],
                aliases=[],
                chemical_properties=[],
                deleted_at=None,
                material_list=[],
                impurity_list=[
                    schemas.sds_section3.SdsSection3ImpurityMaterialCreate(
                        id=0,
                        sds_id=create_sds_second_check_done.uuid,
                        sds_section3_id=0,
                        material_name="ImpurityX",
                        concentration="0.5%",
                        encs_number="5678",
                        ishl_number="4321",
                        is_stated=True,
                        concentration_inequality_sign=1,
                        concentration_unit="%",
                        concentration_min=0.1,
                        concentration_max=1.0,
                        deleted_at=None,
                        cas_list=[
                            schemas.sds_section3.SdsSection3ImpurityCasCreate(
                                sds_id=create_sds_second_check_done.uuid,
                                cas_number="111-222-333",
                                deleted_at=None,
                            )
                        ],
                    )
                ],
            ),
            sds_section9_list=[],
            sds_section1_manufacturers=[],
            sds_section1_importers=[],
            sds_section8_acgih_list=[],
            sds_section8_dnel_dmel_list=[],
            sds_section8_jsoh_list=[],
            sds_section15_list=[],
            deleted_at=None,
        )],
    )
    db.commit()

    sds_products = crud.sds_section.get_sds_products(
        db=db, uuid=create_sds_second_check_done.uuid
    )

    assert (
        len(sds_products) == len(create_sds_second_check_done.sds_products) + 1
    )


def test_sds_section3_impurities(
    db: "Session",
    create_company,
    create_user,
    create_sds_second_check_done,
    teardown,
):
    # Create a section3 with impurities using the existing create_sds_products logic
    crud.sds_section.create_sds_products(
        db=db,
        list_obj_in=[schemas.SdsProductCreate(
            sds_id=create_sds_second_check_done.uuid,
            name="test",
            sds_section2_label=schemas.SdsSection2LabelCreate(
                sds_id=create_sds_second_check_done.uuid,
                sds_product_id=0,
                id=0,
                bomb=True,
                fire=True,
                fire_circle=True,
                gas=True,
                toxic=True,
                corrosion=True,
                exclamation=True,
                health=True,
                environment=True,
                signal_words="",
                deleted_at=None,
            ),
            sds_section2_list=[],
            sds_section3=schemas.SdsSection3Create(
                id=0,
                sds_id=create_sds_second_check_done.uuid,
                sds_product_id=0,
                composition_id=100,
                synonyms=[],
                aliases=[],
                chemical_properties=[],
                deleted_at=None,
                material_list=[],
                impurity_list=[
                    schemas.sds_section3.SdsSection3ImpurityMaterialCreate(
                        id=0,
                        sds_id=create_sds_second_check_done.uuid,
                        sds_section3_id=0,
                        material_name="ImpurityY",
                        concentration="1.5%",
                        encs_number="9999",
                        ishl_number="8888",
                        is_stated=False,
                        concentration_inequality_sign=2,
                        concentration_unit="ppm",
                        concentration_min=0.2,
                        concentration_max=2.0,
                        deleted_at=None,
                        cas_list=[
                            schemas.sds_section3.SdsSection3ImpurityCasCreate(
                                sds_id=create_sds_second_check_done.uuid,
                                cas_number="222-333-444",
                                deleted_at=None,
                            )
                        ],
                    )
                ],
            ),
            sds_section9_list=[],
            sds_section1_manufacturers=[],
            sds_section1_importers=[],
            sds_section8_acgih_list=[],
            sds_section8_dnel_dmel_list=[],
            sds_section8_jsoh_list=[],
            sds_section15_list=[],
            deleted_at=None,
        )],
    )
    db.commit()

    # Now test get_sds_section3 directly
    sds_section3_list = crud.sds_section.get_sds_section3(
        db=db, uuid=create_sds_second_check_done.uuid
    )
    assert len(sds_section3_list) > 0
    section3 = sds_section3_list[-1]
    assert hasattr(section3, "impurity_list"), "impurity_list missing in section3"
    assert len(section3.impurity_list) == 1
    impurity = section3.impurity_list[0]
    assert impurity.material_name == "ImpurityY"
    assert impurity.concentration == "1.5%"
    assert impurity.encs_number == "9999"
    assert impurity.ishl_number == "8888"
    assert impurity.is_stated is False
    assert impurity.concentration_inequality_sign == 2
    assert impurity.concentration_unit == "ppm"
    assert impurity.concentration_min == 0.2
    assert impurity.concentration_max == 2.0
    assert hasattr(impurity, "cas_list"), "cas_list missing in impurity material"
    assert len(impurity.cas_list) == 1
    impurity_cas = impurity.cas_list[0]
    assert impurity_cas.cas_number == "222-333-444"