import uuid
from datetime import datetime, timezone

import pytest
from app.constant.enum import (CompanyFeatureId, PlanId, RoleId)
from app.core.config import settings
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session
from fastapi import status
from app.tests.utils.company import create_company_v2, create_department_v2, create_user_v2, create_sds_v2, create_tag_v2
from app.models.sds_product_code import SdsProductCode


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
def test_download_company_sdses_csv_by_user_role(
    client: TestClient,
    teardown_before_test,
    db: Session,
    teardown,
    role_id,
    expected_status,
) -> None:
    company = create_company_v2(db=db, plan_id=PlanId.PAID_UNLIMITED, active_features=[CompanyFeatureId.MANAGE_USER_PERMISSION.value])
    department = create_department_v2(db=db, company_id=company.uuid, name="開発部門")

    user = create_user_v2(
        db=db,
        client=client,
        company_id=company.uuid,
        departments=[department],
        role_id=role_id,
    )
    create_sds_v2(db=db, company=company, departments=[department], user=user["user"])
    db.commit()

    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{company.uuid}/sdses/download/csv",  # noqa
        headers=user["token_headers"],
    )

    assert r.status_code == expected_status, (
        f"Expected status {expected_status}, got {response.status_code}. "
        f"Response: {response.text}"
    )


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
@pytest.mark.parametrize(
    ["role_id", "expected_status"],
    [
      pytest.param(RoleId.USER_ADMIN, status.HTTP_200_OK, id="success"),
    ],
)
def test_download_company_sdses_csv_success(
    client: TestClient,
    teardown_before_test,
    db: Session,
    teardown,
    role_id,
    expected_status,
) -> None:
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
    for i in range(10):
        sds_uuid = str(uuid.uuid4())
        product_code_uuid = str(uuid.uuid4())
        sds_id_list.append(sds_uuid)
        sds = create_sds_v2(
            db=db,
            sds_id=sds_uuid,
            company=company,
            departments=[departments[i]],
            tags=[tags[i]],
            product_codes=[SdsProductCode(product_code=str(i), uuid=product_code_uuid)],
            user=user["user"],
            assessed_at=datetime(2022, 9, i+1, 0, 0, tzinfo=timezone.utc).date(),
            supplier_confirmed_at=datetime(2022, 9, i+1, 0, 0, tzinfo=timezone.utc).date(),
        )
        sds_name_list.append(sds.name)
    db.commit()

    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{company.uuid}/sdses/download/csv",  # noqa
        params={"sds_uuid_list": sds_id_list},
        headers=user["token_headers"],
    )

    assert r.status_code == expected_status
    csv_content = r.content

    import csv
    import io
    csv_text = csv_content.decode("utf-8")

    # 2. CSVを解析
    csv_reader = csv.reader(io.StringIO(csv_text))

    # 3. 1行ずつ表示
    for i, row in enumerate(csv_reader):
        if i == 0:
            continue
        id = 9 - i
        row[0] == sds_id_list[id]
        row[1] == sds_name_list[id]
        row[2] == datetime(2022, 9, i+1, 0, 0, tzinfo=timezone.utc).date().isoformat()
        row[3] == datetime(2022, 9, i+1, 0, 0, tzinfo=timezone.utc).date().isoformat()
        row[4] == departments[id].name
        row[5] == tags[id].name
        row[6] == str(id)