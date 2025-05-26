import datetime
import pytest
import uuid
from dateutil.relativedelta import relativedelta
from app.core.config import settings
from app.constant.enum import CompanyFeatureId, RoleId, StatusId
from app.models.sds_edit_history import SdsEditHistory, SdsEditHistoryDetail
from app.tests.utils.company import (create_company_v2,
                                     create_sds_v2, create_user_v2,
                                     )

from fastapi import status
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session


@pytest.mark.freeze_time(datetime.datetime(2025, 5, 10, 20, 0))
@pytest.mark.parametrize(
    ["role_id", "expected_status"],
    [
        pytest.param(RoleId.USER_ADMIN, status.HTTP_200_OK, id="success"),
        pytest.param(RoleId.USER_EDITOR, status.HTTP_200_OK, id="success"),
        pytest.param(RoleId.USER_VIEWER, status.HTTP_200_OK, id="success"),
    ],
)
def test_get_sdses_edit_history(
    client: TestClient,
    teardown_before_test,
    role_id,
    expected_status,
    db: Session,
    teardown,
) -> None:

    company = create_company_v2(db=db, active_features=[CompanyFeatureId.MANAGE_SDS_EDIT_HISTORY.value])
    user_info = create_user_v2(
        db=db,
        client=client,
        company_id=company.uuid,
        role_id=role_id,
    )
    sds = create_sds_v2(
        db=db,
        company=company,
        user=user_info["user"],
        status_id=StatusId.SECOND_CHECK_DONE,
    )

    target_at = datetime.datetime.now()
    for i in range(2):
        history = SdsEditHistory(
            uuid=uuid.uuid4(),
            sds_id=sds.uuid,
            user_id=user_info["user"].uuid,
            edited_at=target_at + relativedelta(days=i),
        )
        db.add(history)
        for j in range(3):
            detail = SdsEditHistoryDetail(
                uuid=uuid.uuid4(),
                sds_edit_history_id=history.uuid,
                section=2,
                edit_entity="sds_section2_label",
                action=["insert", "update", "delete"][j % 3],
                column_type="text",
                column_name="label",
                column_name_ja="ラベル",
                column_name_en="label",
                before_value="",
                before_value_ja="",
                before_value_en="",
                after_value="fire",
                after_value_ja="炎",
                after_value_en="fire",
                value_prefix="",
                value_prefix_ja="",
                value_prefix_en="",
            )
            db.add(detail)
    db.commit()

    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{company.uuid}/sdses/{sds.uuid}/edit_histories",
        headers=user_info["token_headers"],
    )
    response = r.json()
    assert r.status_code == expected_status

    assert isinstance(response, list)
    assert len(response) == 2


@pytest.mark.freeze_time(datetime.datetime(2025, 5, 10, 20, 0))
@pytest.mark.parametrize(
    ["role_id", "expected_status"],
    [
        pytest.param(RoleId.USER_ADMIN, status.HTTP_400_BAD_REQUEST, id="success"),
        pytest.param(RoleId.USER_EDITOR, status.HTTP_400_BAD_REQUEST, id="success"),
        pytest.param(RoleId.USER_VIEWER, status.HTTP_400_BAD_REQUEST, id="success"),
    ],
)
def test_get_sdses_edit_history_with_no_company_feature(
    client: TestClient,
    teardown_before_test,
    role_id,
    expected_status,
    db: Session,
    teardown,
) -> None:
    company = create_company_v2(db=db)
    user_info = create_user_v2(
        db=db,
        client=client,
        company_id=company.uuid,
        role_id=role_id,
    )
    sds = create_sds_v2(
        db=db,
        company=company,
        user=user_info["user"],
        status_id=StatusId.SECOND_CHECK_DONE,
    )

    db.commit()

    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{company.uuid}/sdses/{sds.uuid}/edit_histories",
        headers=user_info["token_headers"],
    )
    assert r.status_code == expected_status
