import uuid
from datetime import datetime, timezone

import pytest
from app.constant.enum import (CompanyFeatureId, PlanId, RoleId)
from app.core.config import settings
from fastapi.testclient import TestClient
from unittest.mock import patch
from sqlalchemy.orm import Session
from fastapi import status
from app.tests.utils.company import create_company_v2, create_department_v2, create_user_v2, create_sds_v2, create_tag_v2

# Assuming this is defined in your code
BULK_PDF_DOWNLOAD_MONTHLY_LIMIT = 10

@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
@pytest.mark.parametrize(
    [
        "role_id", 
        "plan_id", 
        "download_count", 
        "select_whole_sdses", 
        "sds_uuid_list", 
        "expected_status",
    ],
    [
        # Existing role-based tests
        pytest.param(RoleId.USER_ADMIN, PlanId.PAID_UNLIMITED, 0, True, [], status.HTTP_200_OK, id="success_admin_zero_downloads"),
        pytest.param(RoleId.USER_EDITOR, PlanId.PAID_UNLIMITED, 0, True, [], status.HTTP_200_OK, id="success_editor_zero_downloads"),
        pytest.param(RoleId.USER_DOWNLOADABLE_VIEWER, PlanId.PAID_UNLIMITED, 0, True, [], status.HTTP_200_OK, id="success_downloadable_viewer_zero_downloads"),
        pytest.param(RoleId.USER_VIEWER, PlanId.PAID_UNLIMITED, 0, True, [], status.HTTP_403_FORBIDDEN, id="fail_viewer"),
        
        # Plan-based test
        pytest.param(RoleId.USER_ADMIN, PlanId.FREE, 0, True, [], status.HTTP_402_PAYMENT_REQUIRED, id="fail_free_plan"),
        
        # Download count tests
        pytest.param(RoleId.USER_ADMIN, PlanId.PAID_UNLIMITED, BULK_PDF_DOWNLOAD_MONTHLY_LIMIT - 1, True, [], status.HTTP_200_OK, id="success_one_below_limit"),
        pytest.param(RoleId.USER_ADMIN, PlanId.PAID_UNLIMITED, BULK_PDF_DOWNLOAD_MONTHLY_LIMIT, True, [], status.HTTP_402_PAYMENT_REQUIRED, id="fail_exactly_at_limit"),
        pytest.param(RoleId.USER_ADMIN, PlanId.PAID_UNLIMITED, BULK_PDF_DOWNLOAD_MONTHLY_LIMIT + 1, True, [], status.HTTP_402_PAYMENT_REQUIRED, id="fail_one_above_limit"),
        pytest.param(RoleId.USER_ADMIN, PlanId.PAID_UNLIMITED, 1, True, [], status.HTTP_200_OK, id="success_one_download"),
        pytest.param(RoleId.USER_ADMIN, PlanId.PAID_UNLIMITED, BULK_PDF_DOWNLOAD_MONTHLY_LIMIT // 2, True, [], status.HTTP_200_OK, id="success_half_limit"),
        pytest.param(RoleId.USER_ADMIN, PlanId.PAID_UNLIMITED, 100, True, [], status.HTTP_402_PAYMENT_REQUIRED, id="fail_far_above_limit"),
        
        # SDS selection test
        pytest.param(RoleId.USER_ADMIN, PlanId.PAID_UNLIMITED, 0, False, [], status.HTTP_400_BAD_REQUEST, id="fail_empty_sds_selection"),
    ],
)
def test_download_pdf_by_user_role(
    client: TestClient,
    teardown_before_test,
    db: Session,
    teardown,
    role_id,
    plan_id,
    download_count,
    select_whole_sdses,
    sds_uuid_list,
    expected_status,
) -> None:
    # Create company with specified plan
    company = create_company_v2(
        db=db, 
        plan_id=plan_id, 
        active_features=[CompanyFeatureId.MANAGE_USER_PERMISSION.value] if plan_id != PlanId.FREE else []
    )
    department = create_department_v2(db=db, company_id=company.uuid, name="開発部門")

    # Create user with specified role
    user = create_user_v2(
        db=db,
        client=client,
        company_id=company.uuid,
        departments=[department],
        role_id=role_id,
    )
    
    # Create SDS
    sds = create_sds_v2(db=db, company=company, departments=[department], user=user["user"])

    # Prepare URL with appropriate query params
    url = f"{settings.API_SERVER_PATH_PREFIX}/companies/{company.uuid}/sdses/download/pdf"
    if not select_whole_sdses:
        url += f"?whole=false"
        if sds_uuid_list:
            url += f"&sds_uuids={','.join(sds_uuid_list)}"
    else:
        url += "?whole=true"

    r = client.get(
        url,
        headers=user["token_headers"],
    )

    with patch('app.crud.bulk_download_log.count_log', return_value=download_count):
        r = client.get(
            url,
            headers=user["token_headers"],
        )

    assert r.status_code == expected_status