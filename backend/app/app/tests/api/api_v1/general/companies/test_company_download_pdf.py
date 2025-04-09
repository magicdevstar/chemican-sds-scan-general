import uuid
from datetime import datetime, timezone

import pytest
from app.constant.enum import (CompanyFeatureId, PlanId, RoleId)
from app.core.config import settings
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session
from fastapi import status
from app.tests.utils.company import create_company_v2, create_department_v2, create_user_v2, create_sds_v2, create_tag_v2


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
@pytest.mark.parametrize(
    ["role_id", "expected_status"],
    [
      pytest.param(RoleId.USER_ADMIN, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_EDITOR, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_DOWNLOADABLE_VIEWER, status.HTTP_200_OK, id="success"),
      pytest.param(RoleId.USER_VIEWER, status.HTTP_403_FORBIDDEN, id="fail"),
    ],
)
def test_download_pdf_by_user_role(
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
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{company.uuid}/sdses/download/pdf",
        headers=user["token_headers"],
    )

    assert r.status_code == expected_status, (
        f"Expected status {expected_status}, got {r.status_code}. "
        f"Response: {r.text}"
    )


