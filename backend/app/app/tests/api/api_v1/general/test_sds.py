import datetime

import pytest
from app import crud
from app.constant.enum import RoleId, StatusId
from app.core.config import settings
from app.tests.utils.company import create_company_v2, create_department_v2, create_sds_v2, create_user_v2
from app.schemas.sds import SdsAttributeIncludes
from fastapi import status
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_reanalysis_sds_success(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_second_check_done,
    create_admin_company,
    create_admin_user,
    create_assistant_log_cross_check_admin,
    create_assistant_user,
    create_assistant_log,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    data = {
        "comment": "test",
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/sdses/{create_sds_second_check_done.uuid}/reanalysis",  # noqa
        headers=normal_user_token_headers,
        json=data,
    )

    assert r.status_code == 200

    sds = crud.sds.get_sds(
        db=db,
        uuid=create_sds_second_check_done.uuid,
        includes=SdsAttributeIncludes(
            has_assistant_log=True,
            has_assistant_log_cross_check=True,
        )
    )
    assert sds.status_id == StatusId.ASSORT # type: ignore
    assert len(sds.assistant_logs) == 0 # type: ignore
    assert len(sds.assistant_log_cross_checks) == 0 # type: ignore


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_reanalysis_sds_fail_with_status_id_is_not_second_check_done(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_first_check_processing_nodata,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    data = {
        "comment": "test",
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/sdses/{create_sds_first_check_processing_nodata.uuid}/reanalysis",  # noqa
        headers=normal_user_token_headers,
        json=data,
    )

    assert r.status_code == 400

    sds = crud.sds.get_sds(
        db=db,
        uuid=create_sds_first_check_processing_nodata.uuid,
        includes=SdsAttributeIncludes(
            has_assistant_log=True,
            has_assistant_log_cross_check=True,
        )
    )
    assert sds.status_id == StatusId.FIRST_CHECK_PROCESSING # type: ignore


@pytest.mark.freeze_time(datetime.datetime(2022, 9, 10, 20, 0))
def test_reanalysis_sds_fail_with_other_company_user(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_second_check_done,
    create_subscribed_free_other_company,
    create_other_company_user,
    other_company_user_token_headers,
    db: Session,
    teardown,
) -> None:
    data = {
        "comment": "test",
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/sdses/{create_sds_second_check_done.uuid}/reanalysis",  # noqa
        headers=other_company_user_token_headers,
        json=data,
    )

    assert r.status_code == 400

    sds = crud.sds.get_sds(
        db=db,
        uuid=create_sds_second_check_done.uuid,
        includes=SdsAttributeIncludes(
            has_assistant_log=True,
            has_assistant_log_cross_check=True,
        )
    )
    assert sds.status_id == StatusId.SECOND_CHECK_DONE # type: ignore


@pytest.mark.parametrize(
    ["role_id", "expected_status"],
    [
        pytest.param(RoleId.USER_EDITOR, status.HTTP_400_BAD_REQUEST),
        pytest.param(RoleId.USER_ADMIN, status.HTTP_200_OK),
    ]
)
def test_reanalysis_sds_with_other_department(
    client: TestClient,
    teardown_before_test,
    db: Session,
    teardown,
    role_id,
    expected_status,
) -> None:
    company = create_company_v2(db=db)
    user_info = create_user_v2(db=db, client=client, company_id=company.uuid, role_id=role_id)
    other_department = create_department_v2(db=db, company_id=company.uuid, name="他部署")
    sds = create_sds_v2(db=db, company=company, user=user_info["user"], status_id=StatusId.SECOND_CHECK_DONE, departments=[other_department])

    data = {
        "comment": "test",
    }
    r = client.post(
        f"{settings.API_SERVER_PATH_PREFIX}/sdses/{sds.uuid}/reanalysis",  # noqa
        headers=user_info["token_headers"],
        json=data,
    )
