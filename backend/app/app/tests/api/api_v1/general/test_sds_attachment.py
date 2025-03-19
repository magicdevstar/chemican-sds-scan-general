import uuid
from datetime import datetime, timezone

import pytest
from app.models.sds_attachment import SdsAttachment
from app.constant.enum import CompanyFeatureId, RoleId
from app.core.config import settings
from app.tests.utils.company import (create_company_v2,
                                     create_sds_v2, create_user_v2,
                                     )
from fastapi import status
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session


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
def test_get_company_sds_attachment(
    client: TestClient,
    teardown_before_test,
    role_id,
    expected_status,
    db: Session,
    teardown,
    mock_get_file_success,
) -> None:
    company = create_company_v2(db=db, active_features=[CompanyFeatureId.MANAGE_IP_ADDRESS.value])
    user_info = create_user_v2(
        db=db,
        client=client,
        company_id=company.uuid,
        role_id=role_id,
    )
    attachment_id = uuid.uuid4()
    sds = create_sds_v2(
        db=db,
        company=company,
        user=user_info["user"],
        attachments=[
            SdsAttachment(
                uuid=attachment_id,
                name="attachment_name_mock",
                mime_type="application/pdf",
            )
        ],
    )

    db.commit()

    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{company.uuid}/sdses/{sds.uuid}/attachments/{attachment_id}",
         headers=user_info["token_headers"],
    )
    assert r.status_code == expected_status
