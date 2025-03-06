import json
import uuid
from datetime import datetime, timezone

import pytest
from app.constant.enum import (CompanyFeatureId, PlanId, RoleId)
from app.core.config import settings
from app import crud
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session
from fastapi import status
from app.tests.utils.company import create_company_v2, create_department_v2, create_user_v2, create_sds_v2, create_tag_v2
from app.models.sds_product_code import SdsProductCode
from app.api.api_v1.endpoints.general.company import process_background_updates

sds_uuid_list = [
    "ba3c4113-a4a9-9eb7-01f6-de5fc175255b",
    "006741f3-29ca-815b-36d8-38c590532445",
    "3d598ce8-c808-62ce-49ce-ca507443aa55",
    "8497b242-6d87-04c5-9b7d-d76f15cf9e49",
    "b84adeba-b1a1-7af0-7dc9-3ae6597eddc5",
    "1b9b4d14-a8aa-1ebd-94de-c770f9739103",
    "e7040eb5-58d6-3db7-629e-e77392f19a15",
    "d0374fc1-b690-0569-bca1-93ab7c814691",
    "69c954fe-12ee-b4cc-83aa-a7f3f882b166",
    "fda5da5d-6e96-37ed-04e4-6039cb789292",
]
filename_list = [
    "0.pdf",
    "1.pdf",
    "2.pdf",
    "3.pdf",
    "4.pdf",
    "5.pdf",
    "6.pdf",
    "7.pdf",
    "8.pdf",
    "9.pdf",
]
assessed_at_list = [
    "2025-01-01",
    "2025-01-02",
    "2025-01-03",
    "2025-01-04",
    "2025-01-05",
    "2025-01-06",
    "2025-01-07",
    "2025-01-08",
    "2025-01-09",
    "2025-01-10",
]
supplier_confirmed_at_list = [
    "2025-02-14",
    "2025-02-15",
    "2025-02-16",
    "2025-02-17",
    "2025-02-18",
    "2025-02-19",
    "2025-02-20",
    "2025-02-21",
    "2025-02-22",
    "2025-02-23",
]
department_list = [
    "開発部門0",
    "開発部門1",
    "開発部門2",
    "開発部門3",
    "開発部門4",
    "開発部門5",
    "開発部門6",
    "開発部門7",
    "開発部門8",
    "開発部門9",
]
tag_list = [
    "タグ0",
    "タグ1",
    "タグ2",
    "タグ3",
    "タグ4",
    "タグ5",
    "タグ6",
    "タグ7",
    "タグ8",
    "タグ9",
]
sds_product_code_list = [
    "0",
    "1",
    "2",
    "3",
    "4",
    "5",
    "6",
    "7",
    "8",
    "9",
]

@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
@pytest.mark.parametrize(
    ["role_id", "expected_status"],
    [
      pytest.param(RoleId.USER_ADMIN, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_EDITOR, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_DOWNLOADABLE_VIEWER, status.HTTP_403_FORBIDDEN, id="fail"),
      pytest.param(RoleId.USER_VIEWER, status.HTTP_403_FORBIDDEN, id="fail"),
    ],
)
def test_batch_patch_sdses_csv_by_user_role(
    client: TestClient,
    teardown_before_test,
    db: Session,
    teardown,
    role_id,
    expected_status,
    mocker,
    mock_send_email,
) -> None:
    body = "[{\"ファイルの固有ID\":\"ba3c4113-a4a9-9eb7-01f6-de5fc175255b\",\"PDFのファイル名\":\"0\",\"リスクアセスメント実施日\":\"2025-01-01\",\"サプライヤーへの確認日\":\"2025-02-14\",\"担当部署\":\"開発部門0\",\"タグ\":\"タグ0\",\"製品コード\":\"0\"},{\"ファイルの固有ID\":\"006741f3-29ca-815b-36d8-38c590532445\",\"PDFのファイル名\":\"1\",\"リスクアセスメント実施日\":\"2025-01-02\",\"サプライヤーへの確認日\":\"2025-02-15\",\"担当部署\":\"開発部門1\",\"タグ\":\"タグ1\",\"製品コード\":\"1\"},{\"ファイルの固有ID\":\"3d598ce8-c808-62ce-49ce-ca507443aa55\",\"PDFのファイル名\":\"2\",\"リスクアセスメント実施日\":\"2025-01-03\",\"サプライヤーへの確認日\":\"2025-02-16\",\"担当部署\":\"開発部門2\",\"タグ\":\"タグ2\",\"製品コード\":\"2\"},{\"ファイルの固有ID\":\"8497b242-6d87-04c5-9b7d-d76f15cf9e49\",\"PDFのファイル名\":\"3\",\"リスクアセスメント実施日\":\"2025-01-04\",\"サプライヤーへの確認日\":\"2025-02-17\",\"担当部署\":\"開発部門3\",\"タグ\":\"タグ3\",\"製品コード\":\"3\"},{\"ファイルの固有ID\":\"b84adeba-b1a1-7af0-7dc9-3ae6597eddc5\",\"PDFのファイル名\":\"4\",\"リスクアセスメント実施日\":\"2025-01-05\",\"サプライヤーへの確認日\":\"2025-02-18\",\"担当部署\":\"開発部門4\",\"タグ\":\"タグ4\",\"製品コード\":\"4\"},{\"ファイルの固有ID\":\"1b9b4d14-a8aa-1ebd-94de-c770f9739103\",\"PDFのファイル名\":\"5\",\"リスクアセスメント実施日\":\"2025-01-06\",\"サプライヤーへの確認日\":\"2025-02-19\",\"担当部署\":\"開発部門5\",\"タグ\":\"タグ5\",\"製品コード\":\"5\"},{\"ファイルの固有ID\":\"e7040eb5-58d6-3db7-629e-e77392f19a15\",\"PDFのファイル名\":\"6\",\"リスクアセスメント実施日\":\"2025-01-07\",\"サプライヤーへの確認日\":\"2025-02-20\",\"担当部署\":\"開発部門6\",\"タグ\":\"タグ6\",\"製品コード\":\"6\"},{\"ファイルの固有ID\":\"d0374fc1-b690-0569-bca1-93ab7c814691\",\"PDFのファイル名\":\"7\",\"リスクアセスメント実施日\":\"2025-01-08\",\"サプライヤーへの確認日\":\"2025-02-21\",\"担当部署\":\"開発部門7\",\"タグ\":\"タグ7\",\"製品コード\":\"7\"},{\"ファイルの固有ID\":\"69c954fe-12ee-b4cc-83aa-a7f3f882b166\",\"PDFのファイル名\":\"8\",\"リスクアセスメント実施日\":\"2025-01-09\",\"サプライヤーへの確認日\":\"2025-02-22\",\"担当部署\":\"開発部門8\",\"タグ\":\"タグ8\",\"製品コード\":\"8\"},{\"ファイルの固有ID\":\"fda5da5d-6e96-37ed-04e4-6039cb789292\",\"PDFのファイル名\":\"9\",\"リスクアセスメント実施日\":\"2025-01-10\",\"サプライヤーへの確認日\":\"2025-02-23\",\"担当部署\":\"開発部門9\",\"タグ\":\"タグ9\",\"製品コード\":\"9\"}]"
    company = create_company_v2(db=db, plan_id=PlanId.PAID_UNLIMITED, active_features=[CompanyFeatureId.MANAGE_USER_PERMISSION.value])
    departments = []
    tags = []
    for i in range(10):
        department = create_department_v2(db=db, company_id=company.uuid, name=f"開発部門{i}")
        departments.append(department)

        tag = create_tag_v2(db=db, company_id=company.uuid, name=f"タグ{i}")
        tags.append(tag)
    user = create_user_v2(
        db=db,
        client=client,
        company_id=company.uuid,
        departments=[department],
        role_id=role_id,
    )
    # create_sds_v2を使って、様々な種類のSDSを10個作成したい
    sds_id_list = []
    sds_name_list = []
    sds_list = []
    for i in range(10):
        sds_uuid = sds_uuid_list[i]
        sds_id_list.append(sds_uuid)
        sds = create_sds_v2(
            db=db,
            sds_id=sds_uuid,
            company=company,
            departments=[],
            tags=[],
            product_codes=[],
            user=user["user"],
            assessed_at=datetime(2020, 9, i+1, 0, 0, tzinfo=timezone.utc).date(),
            supplier_confirmed_at=datetime(2020, 9, i+1, 0, 0, tzinfo=timezone.utc).date(),
        )
        sds_name_list.append(sds.name)
        sds_list.append(sds)
    db.commit()
    parsed_data = json.loads(body)
    mocker.patch(
        "fastapi.BackgroundTasks.add_task",
        side_effect=process_background_updates(
            db=db,
            company_id=company.uuid,
            current_user=user["user"],
            user_permissions=[],
            parsed_data=parsed_data,
            sdses=sds_list
        ),
    )
    r = client.patch(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{company.uuid}/sdses/batch_patch",  # noqa
        headers=user["token_headers"],
        json={
            "status_id_list": [0, 10000, 15000, 20000, 30000, 40000, 50000, 60000, 90000, 91000, 10000, 15000, 20000, 30000, 40000],
            "sds_uuid_list": sds_uuid_list,
            "is_selected_whole_sdses": False,
            "sds_data": body,
            "isApproved": True,
        },
    )
    db.commit()

    assert r.status_code == expected_status


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
@pytest.mark.parametrize(
    ["role_id", "expected_status"],
    [
      pytest.param(RoleId.USER_ADMIN, status.HTTP_200_OK, id="success"),
    ],
)
def test_batch_patch_sdses_csv_success(
    client: TestClient,
    teardown_before_test,
    db: Session,
    teardown,
    role_id,
    expected_status,
    mocker,
    mock_send_email,
) -> None:
    body = "[{\"ファイルの固有ID\":\"ba3c4113-a4a9-9eb7-01f6-de5fc175255b\",\"PDFのファイル名\":\"0\",\"リスクアセスメント実施日\":\"2025-01-01\",\"サプライヤーへの確認日\":\"2025-02-14\",\"担当部署\":\"開発部門0\",\"タグ\":\"タグ0\",\"製品コード\":\"0\"},{\"ファイルの固有ID\":\"006741f3-29ca-815b-36d8-38c590532445\",\"PDFのファイル名\":\"1\",\"リスクアセスメント実施日\":\"2025-01-02\",\"サプライヤーへの確認日\":\"2025-02-15\",\"担当部署\":\"開発部門1\",\"タグ\":\"タグ1\",\"製品コード\":\"1\"},{\"ファイルの固有ID\":\"3d598ce8-c808-62ce-49ce-ca507443aa55\",\"PDFのファイル名\":\"2\",\"リスクアセスメント実施日\":\"2025-01-03\",\"サプライヤーへの確認日\":\"2025-02-16\",\"担当部署\":\"開発部門2\",\"タグ\":\"タグ2\",\"製品コード\":\"2\"},{\"ファイルの固有ID\":\"8497b242-6d87-04c5-9b7d-d76f15cf9e49\",\"PDFのファイル名\":\"3\",\"リスクアセスメント実施日\":\"2025-01-04\",\"サプライヤーへの確認日\":\"2025-02-17\",\"担当部署\":\"開発部門3\",\"タグ\":\"タグ3\",\"製品コード\":\"3\"},{\"ファイルの固有ID\":\"b84adeba-b1a1-7af0-7dc9-3ae6597eddc5\",\"PDFのファイル名\":\"4\",\"リスクアセスメント実施日\":\"2025-01-05\",\"サプライヤーへの確認日\":\"2025-02-18\",\"担当部署\":\"開発部門4\",\"タグ\":\"タグ4\",\"製品コード\":\"4\"},{\"ファイルの固有ID\":\"1b9b4d14-a8aa-1ebd-94de-c770f9739103\",\"PDFのファイル名\":\"5\",\"リスクアセスメント実施日\":\"2025-01-06\",\"サプライヤーへの確認日\":\"2025-02-19\",\"担当部署\":\"開発部門5\",\"タグ\":\"タグ5\",\"製品コード\":\"5\"},{\"ファイルの固有ID\":\"e7040eb5-58d6-3db7-629e-e77392f19a15\",\"PDFのファイル名\":\"6\",\"リスクアセスメント実施日\":\"2025-01-07\",\"サプライヤーへの確認日\":\"2025-02-20\",\"担当部署\":\"開発部門6\",\"タグ\":\"タグ6\",\"製品コード\":\"6\"},{\"ファイルの固有ID\":\"d0374fc1-b690-0569-bca1-93ab7c814691\",\"PDFのファイル名\":\"7\",\"リスクアセスメント実施日\":\"2025-01-08\",\"サプライヤーへの確認日\":\"2025-02-21\",\"担当部署\":\"開発部門7\",\"タグ\":\"タグ7\",\"製品コード\":\"7\"},{\"ファイルの固有ID\":\"69c954fe-12ee-b4cc-83aa-a7f3f882b166\",\"PDFのファイル名\":\"8\",\"リスクアセスメント実施日\":\"2025-01-09\",\"サプライヤーへの確認日\":\"2025-02-22\",\"担当部署\":\"開発部門8\",\"タグ\":\"タグ8\",\"製品コード\":\"8\"},{\"ファイルの固有ID\":\"fda5da5d-6e96-37ed-04e4-6039cb789292\",\"PDFのファイル名\":\"9\",\"リスクアセスメント実施日\":\"2025-01-10\",\"サプライヤーへの確認日\":\"2025-02-23\",\"担当部署\":\"開発部門9\",\"タグ\":\"タグ9\",\"製品コード\":\"9\"}]"
    company = create_company_v2(db=db, plan_id=PlanId.PAID_UNLIMITED, active_features=[CompanyFeatureId.MANAGE_USER_PERMISSION.value])
    departments = []
    tags = []
    for i in range(10):
        department = create_department_v2(db=db, company_id=company.uuid, name=f"開発部門{i}")
        departments.append(department)

        tag = create_tag_v2(db=db, company_id=company.uuid, name=f"タグ{i}")
        tags.append(tag)
    user = create_user_v2(
        db=db,
        client=client,
        company_id=company.uuid,
        departments=[department],
        role_id=role_id,
    )
    # create_sds_v2を使って、様々な種類のSDSを10個作成したい
    sds_id_list = []
    sds_name_list = []
    sds_list = []
    for i in range(10):
        sds_uuid = sds_uuid_list[i]
        sds_id_list.append(sds_uuid)
        sds = create_sds_v2(
            db=db,
            sds_id=sds_uuid,
            company=company,
            departments=[],
            tags=[],
            product_codes=[],
            user=user["user"],
            assessed_at=datetime(2020, 9, i+1, 0, 0, tzinfo=timezone.utc).date(),
            supplier_confirmed_at=datetime(2020, 9, i+1, 0, 0, tzinfo=timezone.utc).date(),
        )
        sds_name_list.append(sds.name)
        sds_list.append(sds)
    db.commit()
    parsed_data = json.loads(body)
    mocker.patch(
        "fastapi.BackgroundTasks.add_task",
        side_effect=process_background_updates(
            db=db,
            company_id=company.uuid,
            current_user=user["user"],
            user_permissions=[],
            parsed_data=parsed_data,
            sdses=sds_list
        ),
    )
    r = client.patch(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{company.uuid}/sdses/batch_patch",  # noqa
        headers=user["token_headers"],
        json={
            "status_id_list": [0, 10000, 15000, 20000, 30000, 40000, 50000, 60000, 90000, 91000, 10000, 15000, 20000, 30000, 40000],
            "sds_uuid_list": sds_uuid_list,
            "is_selected_whole_sdses": False,
            "sds_data": body,
            "isApproved": True,
        },
    )
    db.commit()

    for i in range(10):
        sds = crud.sds.get_sds(db=db, uuid=sds_uuid_list[i])
        assert sds.uuid == sds_id_list[i]
        assert sds.name == str(i)
        assert sds.assessed_at.isoformat() == assessed_at_list[i]
        assert sds.supplier_confirmed_at.isoformat() == supplier_confirmed_at_list[i]
        assert sds.departments[0].name == department_list[i]
        assert sds.tags[0].name == tag_list[i]
        assert sds.product_codes[0].product_code == sds_product_code_list[i]

@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
@pytest.mark.parametrize(
    ["role_id", "expected_status"],
    [
      pytest.param(RoleId.USER_ADMIN, status.HTTP_200_OK, id="success"),
    ],
)
def test_batch_patch_sdses_csv_success_to_be_blank(
    client: TestClient,
    teardown_before_test,
    db: Session,
    teardown,
    role_id,
    expected_status,
    mocker,
    mock_send_email,
) -> None:
    body = "[{\"ファイルの固有ID\":\"ba3c4113-a4a9-9eb7-01f6-de5fc175255b\",\"PDFのファイル名\":\"0\",\"リスクアセスメント実施日\":\"\",\"サプライヤーへの確認日\":\"\",\"担当部署\":\"\",\"タグ\":\"\",\"製品コード\":\"\"},{\"ファイルの固有ID\":\"006741f3-29ca-815b-36d8-38c590532445\",\"PDFのファイル名\":\"1\",\"リスクアセスメント実施日\":\"\",\"サプライヤーへの確認日\":\"\",\"担当部署\":\"\",\"タグ\":\"\",\"製品コード\":\"\"},{\"ファイルの固有ID\":\"3d598ce8-c808-62ce-49ce-ca507443aa55\",\"PDFのファイル名\":\"2\",\"リスクアセスメント実施日\":\"\",\"サプライヤーへの確認日\":\"\",\"担当部署\":\"\",\"タグ\":\"\",\"製品コード\":\"\"},{\"ファイルの固有ID\":\"8497b242-6d87-04c5-9b7d-d76f15cf9e49\",\"PDFのファイル名\":\"3\",\"リスクアセスメント実施日\":\"\",\"サプライヤーへの確認日\":\"\",\"担当部署\":\"\",\"タグ\":\"\",\"製品コード\":\"\"},{\"ファイルの固有ID\":\"b84adeba-b1a1-7af0-7dc9-3ae6597eddc5\",\"PDFのファイル名\":\"4\",\"リスクアセスメント実施日\":\"\",\"サプライヤーへの確認日\":\"\",\"担当部署\":\"\",\"タグ\":\"\",\"製品コード\":\"\"},{\"ファイルの固有ID\":\"1b9b4d14-a8aa-1ebd-94de-c770f9739103\",\"PDFのファイル名\":\"5\",\"リスクアセスメント実施日\":\"\",\"サプライヤーへの確認日\":\"\",\"担当部署\":\"\",\"タグ\":\"\",\"製品コード\":\"\"},{\"ファイルの固有ID\":\"e7040eb5-58d6-3db7-629e-e77392f19a15\",\"PDFのファイル名\":\"6\",\"リスクアセスメント実施日\":\"\",\"サプライヤーへの確認日\":\"\",\"担当部署\":\"\",\"タグ\":\"\",\"製品コード\":\"\"},{\"ファイルの固有ID\":\"d0374fc1-b690-0569-bca1-93ab7c814691\",\"PDFのファイル名\":\"7\",\"リスクアセスメント実施日\":\"\",\"サプライヤーへの確認日\":\"\",\"担当部署\":\"\",\"タグ\":\"\",\"製品コード\":\"\"},{\"ファイルの固有ID\":\"69c954fe-12ee-b4cc-83aa-a7f3f882b166\",\"PDFのファイル名\":\"8\",\"リスクアセスメント実施日\":\"\",\"サプライヤーへの確認日\":\"\",\"担当部署\":\"\",\"タグ\":\"\",\"製品コード\":\"\"},{\"ファイルの固有ID\":\"fda5da5d-6e96-37ed-04e4-6039cb789292\",\"PDFのファイル名\":\"9\",\"リスクアセスメント実施日\":\"\",\"サプライヤーへの確認日\":\"\",\"担当部署\":\"\",\"タグ\":\"\",\"製品コード\":\"\"}]"
    company = create_company_v2(db=db, plan_id=PlanId.PAID_UNLIMITED, active_features=[CompanyFeatureId.MANAGE_USER_PERMISSION.value])
    departments = []
    tags = []
    for i in range(10):
        department = create_department_v2(db=db, company_id=company.uuid, name=f"開発部門{i}")
        departments.append(department)

        tag = create_tag_v2(db=db, company_id=company.uuid, name=f"タグ{i}")
        tags.append(tag)
    user = create_user_v2(
        db=db,
        client=client,
        company_id=company.uuid,
        departments=[department],
        role_id=role_id,
    )
    # create_sds_v2を使って、様々な種類のSDSを10個作成したい
    sds_id_list = []
    sds_name_list = []
    sds_list = []
    for i in range(10):
        sds_uuid = sds_uuid_list[i]
        sds_id_list.append(sds_uuid)
        sds = create_sds_v2(
            db=db,
            sds_id=sds_uuid,
            company=company,
            departments=[departments[i]],
            tags=[tags[i]],
            product_codes=[SdsProductCode(product_code=str(i), uuid=str(uuid.uuid4()))],
            user=user["user"],
            assessed_at=datetime(2020, 9, i+1, 0, 0, tzinfo=timezone.utc).date(),
            supplier_confirmed_at=datetime(2020, 9, i+1, 0, 0, tzinfo=timezone.utc).date(),
        )
        sds_name_list.append(sds.name)
        sds_list.append(sds)
    db.commit()
    parsed_data = json.loads(body)
    mocker.patch(
        "fastapi.BackgroundTasks.add_task",
        side_effect=process_background_updates(
            db=db,
            company_id=company.uuid,
            current_user=user["user"],
            user_permissions=[],
            parsed_data=parsed_data,
            sdses=sds_list
        ),
    )
    r = client.patch(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{company.uuid}/sdses/batch_patch",  # noqa
        headers=user["token_headers"],
        json={
            "status_id_list": [0, 10000, 15000, 20000, 30000, 40000, 50000, 60000, 90000, 91000, 10000, 15000, 20000, 30000, 40000],
            "sds_uuid_list": sds_uuid_list,
            "is_selected_whole_sdses": False,
            "sds_data": body,
            "isApproved": True,
        },
    )
    db.commit()

    for i in range(10):
        sds = crud.sds.get_sds(db=db, uuid=sds_uuid_list[i])
        assert sds.uuid == sds_id_list[i]
        assert sds.name == str(i)
        assert sds.assessed_at is None
        assert sds.supplier_confirmed_at is None
        assert len(sds.departments) == 0
        assert len(sds.tags) == 0
        assert len(sds.product_codes) == 0
