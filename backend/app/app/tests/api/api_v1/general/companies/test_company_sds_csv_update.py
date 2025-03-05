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
) -> None:
    mocker.patch(
        "fastapi.BackgroundTasks.add_task",
        side_effect=Exception,
    )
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

    r = client.patch(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{company.uuid}/sdses/batch_patch",  # noqa
        headers=user["token_headers"],
        json={
            "sds_data": "[{\"ファイルの固有ID\":\"7a694443-ad05-4cd1-955d-1669cee6ae56\",\"PDFのファイル名\":\"07033250.pdf\",\"リスクアセスメント実施日\":\"2018-10-01\",\"サプライヤーへの確認日\":\"2020-02-14\",\"担当部署\":\"第1営業部\",\"タグ\":\"初期データ\",\"製品コード\":\"\"},{\"ファイルの固有ID\":\"c0b92328-ea6c-4520-bcda-832695c7ad48\",\"PDFのファイル名\":\"W01W0119-0265JGHEJP.pdf\",\"リスクアセスメント実施日\":\"2018-10-02\",\"サプライヤーへの確認日\":\"2020-02-15\",\"担当部署\":\"第1営業部\",\"タグ\":\"初期データ\",\"製品コード\":\"\"},{\"ファイルの固有ID\":\"e707854b-b7f6-402e-b58a-b4805cb040a5\",\"PDFのファイル名\":\"62136360msds.pdf\",\"リスクアセスメント実施日\":\"2018-10-03\",\"サプライヤーへの確認日\":\"2020-02-16\",\"担当部署\":\"第1営業部\",\"タグ\":\"初期データ\",\"製品コード\":\"\"},{\"ファイルの固有ID\":\"f128908a-775e-4a29-a626-5d467ecadd40\",\"PDFのファイル名\":\"61010189msds.pdf\",\"リスクアセスメント実施日\":\"2018-10-04\",\"サプライヤーへの確認日\":\"2020-02-17\",\"担当部署\":\"第1営業部\",\"タグ\":\"初期データ\",\"製品コード\":\"\"},{\"ファイルの固有ID\":\"f2ff3350-dd7a-426a-b434-6219f0653074\",\"PDFのファイル名\":\"1030_1044__SDS.pdf\",\"リスクアセスメント実施日\":\"2018-10-05\",\"サプライヤーへの確認日\":\"2020-02-18\",\"担当部署\":\"第1営業部\",\"タグ\":\"初期データ\",\"製品コード\":\"\"},{\"ファイルの固有ID\":\"b67d0ef7-09f5-4e45-8e03-2acc3741710a\",\"PDFのファイル名\":\"20180406_71.pdf\",\"リスクアセスメント実施日\":\"2018-10-06\",\"サプライヤーへの確認日\":\"2020-02-19\",\"担当部署\":\"第1営業部\",\"タグ\":\"初期データ\",\"製品コード\":\"\"},{\"ファイルの固有ID\":\"645908cf-92b0-48cf-9808-c1a75bd49c41\",\"PDFのファイル名\":\"common_sds.pdf\",\"リスクアセスメント実施日\":\"2018-10-07\",\"サプライヤーへの確認日\":\"2020-02-20\",\"担当部署\":\"第1営業部\",\"タグ\":\"初期データ\",\"製品コード\":\"\"},{\"ファイルの固有ID\":\"d2c93c5a-3ec8-44bd-9b94-0c9e9d71d712\",\"PDFのファイル名\":\"20230406122835075.pdf\",\"リスクアセスメント実施日\":\"2018-10-08\",\"サプライヤーへの確認日\":\"2020-02-21\",\"担当部署\":\"第1営業部\",\"タグ\":\"初期データ\",\"製品コード\":\"\"},{\"ファイルの固有ID\":\"6356ee1f-7667-45b2-84d4-762ee95d73bf\",\"PDFのファイル名\":\"3406e_J_M.pdf\",\"リスクアセスメント実施日\":\"2018-10-09\",\"サプライヤーへの確認日\":\"2020-02-22\",\"担当部署\":\"第1営業部\",\"タグ\":\"初期データ\",\"製品コード\":\"\"},{\"ファイルの固有ID\":\"608e626a-0c82-458b-80d7-3c8e80336905\",\"PDFのファイル名\":\"G3084791_SDS_GHS_done_20230301.pdf\",\"リスクアセスメント実施日\":\"2018-10-10\",\"サプライヤーへの確認日\":\"2020-02-23\",\"担当部署\":\"第1営業部\",\"タグ\":\"初期データ\",\"製品コード\":\"\"},{\"ファイルの固有ID\":\"41e55121-4bd6-4242-820a-cb0fa03c4edd\",\"PDFのファイル名\":\"CDO01PAG.pdf\",\"リスクアセスメント実施日\":\"2018-10-11\",\"サプライヤーへの確認日\":\"2020-02-24\",\"担当部署\":\"第1営業部\",\"タグ\":\"初期データ\",\"製品コード\":\"\"},{\"ファイルの固有ID\":\"570fa36f-a2cb-4bd2-9604-871333cd431a\",\"PDFのファイル名\":\"B331-10.pdf\",\"リスクアセスメント実施日\":\"2018-10-12\",\"サプライヤーへの確認日\":\"2020-02-25\",\"担当部署\":\"第1営業部\",\"タグ\":\"初期データ\",\"製品コード\":\"\"},{\"ファイルの固有ID\":\"c1852e6e-e4aa-4b31-83fb-4e524ed7a77a\",\"PDFのファイル名\":\"49420jis.pdf\",\"リスクアセスメント実施日\":\"2018-10-13\",\"サプライヤーへの確認日\":\"2020-02-26\",\"担当部署\":\"第1営業部\",\"タグ\":\"初期データ\",\"製品コード\":\"\"},{\"ファイルの固有ID\":\"0914863f-997e-45ab-8a06-a904da2dda14\",\"PDFのファイル名\":\"800-76813j.pdf\",\"リスクアセスメント実施日\":\"2018-10-14\",\"サプライヤーへの確認日\":\"2020-02-27\",\"担当部署\":\"第1営業部\",\"タグ\":\"初期データ\",\"製品コード\":\"\"},{\"ファイルの固有ID\":\"4ff651bb-90d4-4b88-8857-17c7cfeda828\",\"PDFのファイル名\":\"109198_SDS_JP_JA.pdf\",\"リスクアセスメント実施日\":\"2018-10-15\",\"サプライヤーへの確認日\":\"2020-02-28\",\"担当部署\":\"第1営業部\",\"タグ\":\"初期データ\",\"製品コード\":\"\"},{\"ファイルの固有ID\":\"2f69bfc2-0d44-4bf4-95db-1eb7758525a9\",\"PDFのファイル名\":\"e85adcfe009e7e612bb6eaebdb73f0a1.pdf\",\"リスクアセスメント実施日\":\"2018-10-16\",\"サプライヤーへの確認日\":\"2020-02-29\",\"担当部署\":\"第1営業部\",\"タグ\":\"初期データ\",\"製品コード\":\"\"},{\"ファイルの固有ID\":\"beedd4b6-f840-46c4-b260-56476ff835be\",\"PDFのファイル名\":\"SDS-Uranium_Metal_2020.pdf\",\"リスクアセスメント実施日\":\"2018-10-17\",\"サプライヤーへの確認日\":\"2020-03-01\",\"担当部署\":\"第1営業部\",\"タグ\":\"初期データ\",\"製品コード\":\"\"},{\"ファイルの固有ID\":\"a3721a23-110a-4edc-9c6c-da892fec6330\",\"PDFのファイル名\":\"010045.pdf\",\"リスクアセスメント実施日\":\"2018-10-18\",\"サプライヤーへの確認日\":\"2020-03-02\",\"担当部署\":\"第1営業部\",\"タグ\":\"初期データ\",\"製品コード\":\"\"},{\"ファイルの固有ID\":\"c7e08674-d99a-47d0-9e59-d3df11c6ff41\",\"PDFのファイル名\":\"5208a_J_M.pdf\",\"リスクアセスメント実施日\":\"2018-10-19\",\"サプライヤーへの確認日\":\"2020-03-03\",\"担当部署\":\"第1営業部\",\"タグ\":\"初期データ\",\"製品コード\":\"\"},{\"ファイルの固有ID\":\"28cc5819-664f-49ba-a7cc-9c052ab88cf7\",\"PDFのファイル名\":\"TAMAPURE-AA_HF.pdf\",\"リスクアセスメント実施日\":\"2018-10-20\",\"サプライヤーへの確認日\":\"2020-03-04\",\"担当部署\":\"第1営業部\",\"タグ\":\"初期データ\",\"製品コード\":\"\"},{\"ファイルの固有ID\":\"caedff62-0dd4-4e61-8335-406801d8da53\",\"PDFのファイル名\":\"ARY018.pdf\",\"リスクアセスメント実施日\":\"2018-10-21\",\"サプライヤーへの確認日\":\"2020-03-05\",\"担当部署\":\"第1営業部\",\"タグ\":\"初期データ\",\"製品コード\":\"\"},{\"ファイルの固有ID\":\"61310a3f-2545-443a-b0b0-dd0f3e65e290\",\"PDFのファイル名\":\"165212.pdf\",\"リスクアセスメント実施日\":\"2018-10-22\",\"サプライヤーへの確認日\":\"2020-03-06\",\"担当部署\":\"第1営業部\",\"タグ\":\"初期データ\",\"製品コード\":\"\"},{\"ファイルの固有ID\":\"64f5c50c-6c39-49d6-b325-2727ca42c8b8\",\"PDFのファイル名\":\"12147250.pdf\",\"リスクアセスメント実施日\":\"2018-10-23\",\"サプライヤーへの確認日\":\"2020-03-07\",\"担当部署\":\"第1営業部\",\"タグ\":\"初期データ\",\"製品コード\":\"\"},{\"ファイルの固有ID\":\"aa26e1ec-fa2e-4587-bc39-6705d107a3e6\",\"PDFのファイル名\":\"19012150.pdf\",\"リスクアセスメント実施日\":\"2018-10-24\",\"サプライヤーへの確認日\":\"2020-03-08\",\"担当部署\":\"第1営業部\",\"タグ\":\"初期データ\",\"製品コード\":\"\"},{\"ファイルの固有ID\":\"0cf72440-af53-43c0-9aa4-1bc7ed36e8ce\",\"PDFのファイル名\":\"Cd_6A.pdf\",\"リスクアセスメント実施日\":\"2018-10-25\",\"サプライヤーへの確認日\":\"2020-03-09\",\"担当部署\":\"第1営業部\",\"タグ\":\"初期データ\",\"製品コード\":\"\"},{\"ファイルの固有ID\":\"5207bc45-0852-47a4-8ee2-18925e186b38\",\"PDFのファイル名\":\"W01W0119-0941JGHEJP.pdf\",\"リスクアセスメント実施日\":\"2018-10-26\",\"サプライヤーへの確認日\":\"2020-03-10\",\"担当部署\":\"第1営業部\",\"タグ\":\"初期データ\",\"製品コード\":\"\"},{\"ファイルの固有ID\":\"722b2972-53a4-4e8a-814e-9cefb66f0536\",\"PDFのファイル名\":\"03005840.pdf\",\"リスクアセスメント実施日\":\"2018-10-27\",\"サプライヤーへの確認日\":\"2020-03-11\",\"担当部署\":\"第1営業部\",\"タグ\":\"初期データ\",\"製品コード\":\"\"},{\"ファイルの固有ID\":\"9a6725ac-7d68-467f-bf56-ae8bc16bbfad\",\"PDFのファイル名\":\"01571939.pdf\",\"リスクアセスメント実施日\":\"2018-10-28\",\"サプライヤーへの確認日\":\"2020-03-12\",\"担当部署\":\"第1営業部\",\"タグ\":\"初期データ\",\"製品コード\":\"\"},{\"ファイルの固有ID\":\"f64adeff-b12c-45c6-b378-47fa6e4da81e\",\"PDFのファイル名\":\"As_11A.pdf\",\"リスクアセスメント実施日\":\"2018-10-29\",\"サプライヤーへの確認日\":\"2020-03-13\",\"担当部署\":\"第1営業部\",\"タグ\":\"初期データ\",\"製品コード\":\"\"},{\"ファイルの固有ID\":\"dcae5428-66cf-4647-aa5e-ca20bb6ce1d0\",\"PDFのファイル名\":\"02188150.pdf\",\"リスクアセスメント実施日\":\"2018-10-30\",\"サプライヤーへの確認日\":\"2020-03-14\",\"担当部署\":\"第1営業部\",\"タグ\":\"初期データ\",\"製品コード\":\"\"},{\"ファイルの固有ID\":\"7c4c0660-eaca-44dd-a203-253daaab8de2\",\"PDFのファイル名\":\"80240jis.pdf\",\"リスクアセスメント実施日\":\"2018-10-31\",\"サプライヤーへの確認日\":\"2020-03-15\",\"担当部署\":\"第1営業部\",\"タグ\":\"初期データ\",\"製品コード\":\"\"},{\"ファイルの固有ID\":\"ad03a205-f075-4e89-aad2-2f245842b0a3\",\"PDFのファイル名\":\"44770_r_123627-30-5.pdf\",\"リスクアセスメント実施日\":\"2018-11-01\",\"サプライヤーへの確認日\":\"2020-03-16\",\"担当部署\":\"第1営業部\",\"タグ\":\"初期データ,第1営業部\",\"製品コード\":\"\"},{\"ファイルの固有ID\":\"9d1ca0ca-9a5b-4153-b181-5ee1c32d556d\",\"PDFのファイル名\":\"test1.pdf\",\"リスクアセスメント実施日\":\"2018-11-02\",\"サプライヤーへの確認日\":\"2020-03-17\",\"担当部署\":\"第0営業部\",\"タグ\":\"第0営業部\",\"製品コード\":\"\"},{\"ファイルの固有ID\":\"7842a9a8-d209-4092-889e-0efa45b24055\",\"PDFのファイル名\":\"test2.PDF\",\"リスクアセスメント実施日\":\"2018-11-03\",\"サプライヤーへの確認日\":\"2020-03-18\",\"担当部署\":\"第0営業部\",\"タグ\":\"第1営業部\",\"製品コード\":\"\"},{\"ファイルの固有ID\":\"76d2f9e0-8506-4418-9026-15317abd3a5e\",\"PDFのファイル名\":\"test3.pdf\",\"リスクアセスメント実施日\":\"2018-11-04\",\"サプライヤーへの確認日\":\"2020-03-19\",\"担当部署\":\"第0営業部\",\"タグ\":\"第2営業部\",\"製品コード\":\"\"},{\"ファイルの固有ID\":\"2568fbd9-be29-44fc-8677-a76da4e5c4ca\",\"PDFのファイル名\":\"test4.pdf\",\"リスクアセスメント実施日\":\"2018-11-05\",\"サプライヤーへの確認日\":\"2020-03-20\",\"担当部署\":\"第0営業部\",\"タグ\":\"第3営業部\",\"製品コード\":\"\"},{\"ファイルの固有ID\":\"2894086b-e980-4f39-b39f-cc43e7124487\",\"PDFのファイル名\":\"test5.pdf\",\"リスクアセスメント実施日\":\"2018-11-06\",\"サプライヤーへの確認日\":\"2020-03-21\",\"担当部署\":\"第0営業部\",\"タグ\":\"第4営業部\",\"製品コード\":\"\"}]",
            "sds_uuid_list": ["c0b92328-ea6c-4520-bcda-832695c7ad48"],
            "status_id_list": [0, 10000, 15000, 20000, 30000, 40000, 50000, 60000, 90000, 91000, 10000, 15000, 20000, 30000, 40000],
            "is_selected_whole_sdses": False,
            "isApproved": False,
        },
    )

    assert r.status_code == expected_status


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
