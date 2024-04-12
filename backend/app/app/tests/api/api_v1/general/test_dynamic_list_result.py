from datetime import datetime, timezone, timedelta, date
from io import BytesIO
import uuid

from app import crud, schemas
from app.constant.enum import (
    LanguageId,
    SourceTypeId,
    RoleId,
    PlanId,
    StatusId,
    Section2GHSItemId,
)
from app.constant.constant import ACCESS_TOKEN_EXPIRE_MINUTES
from app.core.security import generate_jwt_token
from app.core.config import settings
from app.tests.utils.utils import random_email

from openpyxl import load_workbook
import pytest
from fastapi import status
from fastapi.testclient import TestClient


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0))
def test_get_dynamic_list_results_success_with_normal_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_done,
    create_admin_company,
    create_admin_user,
    normal_user_token_headers,
    create_dynamic_list_results,
    db,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/dynamic_list_results/{create_dynamic_list_results.dynamic_list_id}",  # noqa
        headers=normal_user_token_headers,
    )

    assert r.status_code == 200
    assert len(r.json()) == 1
    assert r.json()[0]["dynamic_list_id"] == create_dynamic_list_results.dynamic_list_id
    assert r.json()[0]["company_id"] == create_company.uuid
    assert r.json()[0]["sds_id"] == create_sds_first_check_done.uuid


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0))
def test_export_dynamic_list_result_success(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_done,
    create_dynamic_list_results,
    normal_user_token_headers,
    db,
) -> None:
    dynamic_list_id = create_dynamic_list_results.dynamic_list_id

    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/dynamic_list_results/{dynamic_list_id}/export",
        headers=normal_user_token_headers,
    )

    assert r.status_code == 200
    assert "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet" in r.headers["Content-Type"]
    assert f"dynamic_list_result_{dynamic_list_id}.xlsx" in r.headers["Content-Disposition"]

    # Excelファイルの内容を確認
    excel_file = BytesIO(r.content)
    workbook = load_workbook(excel_file)
    worksheet = workbook.active

    # 例: シートのB2セルの値を確認
    assert worksheet["B2"].value == "test.pdf"


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0))
def test_post_dynamic_list_results_success_with_normal_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_second_check_done,
    create_admin_company,
    create_admin_user,
    normal_user_token_headers,
    create_dynamic_lists,
    db,
    teardown,
) -> None:
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/dynamic_list_results/{create_dynamic_lists.id}/{create_sds_second_check_done.uuid}",  # noqa
        headers=normal_user_token_headers,
    )

    assert r.status_code == 200
    assert r.json()["dynamic_list_id"] == create_dynamic_lists.id
    assert r.json()["company_id"] == create_company.uuid
    assert r.json()["sds_id"] == create_sds_second_check_done.uuid
    assert r.json()["source"] == SourceTypeId.USER.value
    # cause=f"{today} {current_user.last_name} {current_user.middle_name} {current_user.first_name} 追加"
    assert r.json()["cause"] == f"2022-09-10 {create_user.last_name} {create_user.middle_name} {create_user.first_name} 追加"


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0))
def test_post_dynamic_list_results_fail_with_already_dynamic_list_result(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_second_check_done,
    create_admin_company,
    create_admin_user,
    normal_user_token_headers,
    create_dynamic_list_results,
    db,
    teardown,
) -> None:
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/dynamic_list_results/{create_dynamic_list_results.dynamic_list_id}/{create_sds_second_check_done.uuid}",  # noqa
        headers=normal_user_token_headers,
    )

    assert r.status_code == 400


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0))
def test_delete_dynamic_list_results_success_with_normal_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_second_check_done,
    create_admin_company,
    create_admin_user,
    normal_user_token_headers,
    create_dynamic_list_results,
    db,
    teardown,
) -> None:
    r = client.delete(
        f"{settings.API_SERVER_PATH_PREFIX}/dynamic_list_results/{create_dynamic_list_results.dynamic_list_id}/{create_sds_second_check_done.uuid}",  # noqa
        headers=normal_user_token_headers,
    )

    assert r.status_code == 200
    assert r.json()["dynamic_list_id"] == create_dynamic_list_results.dynamic_list_id
    assert r.json()["company_id"] == create_company.uuid
    assert r.json()["sds_id"] == create_sds_second_check_done.uuid
    assert r.json()["source"] == SourceTypeId.USER.value
    assert r.json()["cause"] == f"-"
    
    dynamic_list_result = crud.dynamic_list_result.get_by_dynamic_list_id_and_sds_id(
        db=db,
        dynamic_list_id=create_dynamic_list_results.dynamic_list_id,
        sds_id=create_sds_second_check_done.uuid,
    )

    assert dynamic_list_result is None


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0))
def test_delete_dynamic_list_results_fail_with_not_found_dynamic_list_result(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_second_check_done,
    create_admin_company,
    create_admin_user,
    normal_user_token_headers,
    create_dynamic_list_results,
    db,
    teardown,
) -> None:
    r = client.delete(
        f"{settings.API_SERVER_PATH_PREFIX}/dynamic_list_results/999/{create_sds_second_check_done.uuid}",
        headers=normal_user_token_headers,
    )

    assert r.status_code == 400


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
@pytest.mark.parametrize(
    ["role_id", "expected_status"],
    [
      pytest.param(RoleId.USER_ADMIN, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_EDITOR, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_VIEWER, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.ADMIN, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.MANAGER, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.SUPERVISOR, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.ASSISTANT, status.HTTP_403_FORBIDDEN, id="fail"),
    ],
)
def test_export_dynamic_list_result(
    client: TestClient,
    teardown_before_test,
    mock_slack_notification,
    role_id,
    expected_status,
    teardown,
    db,
) -> None:
    company_uuid = str(uuid.uuid4())
    company_in = schemas.CompanyCreate(
        name="株式会社ケミカン",
        customer_id="",
        phone="03-1111-1111",
        uuid=company_uuid,
        next_paid_at=None,
        plan_id=PlanId.ENTERPRISE,
        subscription_id="",
        renewed_at=None,
        subscribed_at=None,
    )
    crud.company.create(db, obj_in=company_in)  # noqa: F841

    user_email = random_email()
    user_uuid = str(uuid.uuid4())
    user_in = schemas.UserCreate(
        uuid=user_uuid,
        first_name="",
        last_name="",
        middle_name="",
        email=user_email,
        password=settings.FIRST_SUPERUSER_PASSWORD,
        company_id=company_uuid,
        role_id=role_id,
        phone="03-1111-1111",
        position="-",
        department="-",
        is_active=True,
    )
    crud.user.create(db, obj_in=user_in)  # noqa: F841

    sds_uuid = str(uuid.uuid4())
    sds_in = schemas.sds.SdsCreate(
        id=0,
        uuid=sds_uuid,
        company_id=company_uuid,
        deleted_at=None,
        name="test.pdf",
        replaced_name="test.pdf",
        timestamp=19000000,
        created_by=user_uuid,
        created_department="開発",
        updated_by=user_uuid,
        published_at=date(2015, 4, 14),
        revised_at=date(2020, 4, 14),
        status_id=StatusId.SECOND_CHECK_DONE,
        note="",
        admin_note="管理者用メモ",
        sds_products=[
            schemas.sds_product.SdsProductCreate(
                name="製品A",
                sds_id=sds_uuid,
                deleted_at=None,
                sds_section2_label=schemas.sds_section2_label.SdsSection2LabelCreate(  # noqa E501
                    sds_id=sds_uuid,
                    sds_product_id=0,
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
                        id=0,
                        sds_id=sds_uuid,
                        sds_product_id=0,
                        deleted_at=None,
                        item_id=j,
                        category_id=1000000 + j,
                        sds_section2_hazard_list=[
                            schemas.sds_section2.SdsSection2HazardCreate(
                                id=0,
                                sds_id=sds_uuid,
                                sds_section2_id=0,
                                hazard_id=2000000 + j + k,
                            ) for k in range(5) if j in [Section2GHSItemId.REPRODUCTIVE_TOXICITY, Section2GHSItemId.SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE, Section2GHSItemId.SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE]
                        ],
                    )
                    for j in range(Section2GHSItemId.EXPLOSIVES, Section2GHSItemId.HAZARDOUS_TO_THE_OZONE_LAYER, 1000)
                ],
                sds_section3=schemas.sds_section3.SdsSection3Create(
                    id=0,
                    sds_id=sds_uuid,
                    sds_product_id=0,
                    deleted_at=None,
                    composition_id=0,
                    material_list=[
                        schemas.sds_section3.SdsSection3MaterialCreate(
                            id=0,
                            sds_id=sds_uuid,
                            sds_section3_id=0,
                            material_name="エタノール",
                            concentration="10% >",
                            encs_number="1234",
                            ishl_number="9876",
                            concentration_inequality_sign=9,
                            concentration_unit="%",
                            concentration_min=2.5,
                            concentration_max=90.5,
                            cas_list=[
                                schemas.sds_section3.SdsSection3CasCreate(
                                    sds_id=sds_uuid,
                                    cas_number="123-111-4444",
                                    deleted_at=None,
                                ),
                            ],
                        )
                    ],
                ),
                sds_section1_importers=[
                    schemas.sds_section1.SdsSection1ImporterCreate(
                        sds_id=sds_uuid,
                        sds_product_id=0,
                        name="田中商事株式会社",
                        address="東京都中央区築地1-2-3",
                        phone="012-333-333",
                        email="example@example.com",
                    ),
                ],
                sds_section1_manufacturers=[
                    schemas.sds_section1.SdsSection1ManufacturerCreate(
                        sds_id=sds_uuid,
                        sds_product_id=0,
                        name="富士陶業株式会社",
                        address="静岡県大和1-3-3",
                        phone="084-587-8201",
                        email="example@example.com",
                    ),
                ],
                sds_section8_jsoh_list=[
                    schemas.sds_section8.SdsSection8JSOHCreate(
                        sds_id=sds_uuid,
                        sds_product_id=None,
                        category_concentration_id=200,
                        category_dust_id=200,
                        category_dust_respirable_id=200,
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
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8JSOHCasCreate(  # noqa E501
                                        sds_id=sds_uuid,
                                        cas_number="123-111-4444",
                                    )
                                ],
                            ),
                        ],
                    )
                ],
                sds_section8_dnel_dmel_list=[
                    schemas.sds_section8.SdsSection8DNELDMELCreate(
                        sds_id=sds_uuid,
                        sds_product_id=None,
                        category_user_id=200,
                        category_term_id=200,
                        category_dust_route_id=200,
                        category_measurement_id=200,
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="その他",
                        material_list=[
                            schemas.sds_section8.SdsSection8DNELDMELMaterialCreate(  # noqa E501
                                sds_id=sds_uuid,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8DNELDMELCasCreate(  # noqa E501
                                        sds_id=sds_uuid,
                                        cas_number="123-111-4444",
                                    )
                                ],
                            ),
                        ],
                    )
                ],
                sds_section8_acgih_list=[
                    schemas.sds_section8.SdsSection8ACGIHCreate(
                        sds_id=sds_uuid,
                        category_id=200,
                        concentration=200,
                        concentration_note="許容濃度の記載あり",
                        concentration_unit="ppm",
                        amount=20,
                        amount_note="許容濃度の記載あり",
                        amount_unit="mg/m3",
                        other="コメント",
                        material_list=[
                            schemas.sds_section8.SdsSection8ACGIHMaterialCreate(  # noqa E501
                                sds_id=sds_uuid,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section8.SdsSection8ACGIHCasCreate(  # noqa E501
                                        sds_id=sds_uuid,
                                        cas_number="123-111-4444",
                                    )
                                ],
                            ),
                        ],
                    )
                ],
                sds_section9_list=[
                    schemas.sds_section9.SdsSection9Create(
                        sds_id=sds_uuid,
                        sds_product_id=0,
                        condition="気体",
                        flash_point="1200℃",
                        physical_condition="気体",
                        form="気体",
                        measurement_method="COC",
                    ),
                    schemas.sds_section9.SdsSection9Create(
                        sds_id=sds_uuid,
                        sds_product_id=0,
                        condition="気体",
                        flash_point="1200℃",
                        physical_condition="気体",
                        form="気体",
                        measurement_method="COC",
                    ),
                ],
                sds_section9_flash_point_list=[
                    schemas.sds_section9.SdsSection9FlashPointCreate(
                        sds_id=sds_uuid,
                        sds_product_id=0,
                        flash_point=f"{k}",
                        unit_id=100,
                        flash_point_min=k,
                        flash_point_max=k,
                        flash_point_inequality_sign=k,
                        measurement_method=f"{k}",
                    )
                    for k in range(3)
                ],
                sds_section9_boiling_point_list=[
                    schemas.sds_section9.SdsSection9BoilingPointCreate(
                        sds_id=sds_uuid,
                        sds_product_id=0,
                        boiling_point=f"{k}",
                        unit_id=100,
                        boiling_point_min=k,
                        boiling_point_max=k,
                        boiling_point_inequality_sign=k,
                        measurement_method=f"{k}",
                    )
                    for k in range(3)
                ],
                sds_section15_list=[
                    schemas.sds_section15.SdsSection15Create(
                        sds_id=sds_uuid,
                        sds_product_id=None,
                        law_id=100000000,
                        regulation1_id=200000000,
                        regulation2_id=200000000,
                        regulation3_id=200000000,
                        regulation4_id=200000000,
                        regulation5_id=200000000,
                        applicable=True,
                        text="AI入力",
                        material_list=[
                            schemas.sds_section15.SdsSection15MaterialCreate(
                                sds_id=sds_uuid,
                                material_name="エタノール",
                                cas_list=[
                                    schemas.sds_section15.SdsSection15CasCreate(  # noqa E501
                                        sds_id=sds_uuid,
                                        cas_number="123-111-4444",
                                    )
                                ],
                            ),
                        ],
                    )
                ],
            ),
        ],
        sds_section8_list=[
            schemas.sds_section8.SdsSection8Create(
                id=0,
                sds_id=sds_uuid, skin_protection="あり",
            )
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
    sds = crud.sds.create(db=db, obj_in=sds_in)  # noqa: F841

    dynamic_list_in = schemas.DynamicListCreate(
        name="テスト",
        description="テスト",
        created_by="テスト",
        query="SELECT * FROM sds WHERE company_id = 'd0496d6f-c444-0b45-f051-1b27435723b6'",
        company_id=company_uuid,
    )
    dynamic_list = crud.dynamic_list.create(db=db, obj_in=dynamic_list_in)  # noqa: F841

    db.flush()

    dynamic_list_result_in = schemas.DynamicListResultCreate(
        company_id=company_uuid,
        dynamic_list_id=dynamic_list.id,
        sds_id=sds_uuid,
    )
    dynamic_list_result = crud.dynamic_list_result.create(db=db, obj_in=dynamic_list_result_in)  # noqa: F841

    db.commit()

    access_token = generate_jwt_token(
        uuid=user_uuid,
        delta=timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES),
    )
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/dynamic_list_results/{dynamic_list.id}/export",
        headers={"Authorization": f"Bearer {access_token}"},
    )

    assert r.status_code == expected_status
