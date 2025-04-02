import uuid
from datetime import datetime, timezone

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session
from sqlalchemy.orm import Session, joinedload

from app.constant.enum import (CompanyFeatureId, PlanId, RoleId)
from app.models.sds import Sds
from app.models.user import User
from app.tests.utils.company import create_company_v2, create_department_v2, create_user_v2, create_sds_v2, create_tag_v2
from app.api.api_v1.endpoints.general.company import validate_update, process_sds_updates
import pytest
from datetime import datetime
from app.utils.translator import Translator
from app.models.sds_product_code import SdsProductCode

@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
@pytest.mark.parametrize(
    ["filename_column", "assessed_at_column", "supplier_confirmed_at_column", "department_column", "tag_column", "product_code_column", "error_message"],
    [
      pytest.param("", "2024-01-01", "2024-02-01", "開発部門0", "タグ0", "1234", Translator.t("messages.sds_name_is_not_null"), id="fail_file_name"),
      pytest.param("text.text", "2024-01-01", "2024-02-01", "開発部門0", "タグ0", "1234", Translator.t("messages.sds_file_is_not_pdf"), id="fail_file_name"),
      pytest.param("updated.pdf", "20240101", "2024-02-01", "開発部門0", "タグ0", "1234", Translator.t("messages.sds_risk_assess_date_type"), id="fail_risk_assess_date"),
      pytest.param("updated.pdf", "2024-01-01", "20240201", "開発部門0", "タグ0", "1234", Translator.t("messages.sds_supplier_confirmation_date_type"), id="fail_supplier_confirmation_date"),
      pytest.param("updated.pdf", "2024-01-01", "2024-02-01", "#開発部門0", "タグ0", "1234", Translator.t("messages.sds_department_charator_issue"), id="fail_department_name"),
      pytest.param("updated.pdf", "2024-01-01", "2024-02-01", "開発部門0,#開発部門2", "タグ0", "1234", Translator.t("messages.sds_department_charator_issue"), id="fail_department_name"),
      pytest.param("updated.pdf", "2024-01-01", "2024-02-01", "開発部門0,開発部門2", "タグ0", "1234", f"{Translator.t('messages.sds_department_non_edit')} 開発部門2", id="fail_department_name"),
      pytest.param("updated.pdf", "2024-01-01", "2024-02-01", "開発部門notexist", "タグ0", "1234", f"{Translator.t('messages.sds_department_non_exist')} 開発部門notexist", id="fail_department_name"),
      pytest.param("updated.pdf", "2024-01-01", "2024-02-01", "開発部門0", "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa", "1234", Translator.t("messages.sds_tag_name_is_not_over_45"), id="fail_tag_name"),
      pytest.param("updated.pdf", "2024-01-01", "2024-02-01", "開発部門0", "タグnotexist", "1234", f"{Translator.t('messages.tag_name_invalid')} タグnotexist", id="fail_tag_name"),
    ],
)
def test_validate_update_fail_pattern(
    client: TestClient,
    teardown_before_test,
    db: Session,
    teardown,
    filename_column,
    assessed_at_column,
    supplier_confirmed_at_column,
    product_code_column,
    tag_column,
    department_column,
    error_message,
):
    company_id = str(uuid.uuid4())
    user_id = str(uuid.uuid4())
    company = create_company_v2(db=db, plan_id=PlanId.PAID_UNLIMITED, active_features=[CompanyFeatureId.MANAGE_USER_PERMISSION.value], company_id=company_id)
    departments = []
    tags = []
    for i in range(10):
        department = create_department_v2(db=db, company_id=company_id, name=f"開発部門{i}")
        departments.append(department)

        tag = create_tag_v2(db=db, company_id=company_id, name=f"タグ{i}")
        tags.append(tag)
    
    user = create_user_v2(
        db=db,
        client=client,
        user_id=user_id,
        company_id=company_id,
        departments=[departments[0]],
        role_id=RoleId.USER_ADMIN,
    )
    _user = User(
        uuid=user_id,
        company_id=company_id,
        role_id=RoleId.USER_ADMIN,
        departments=[departments[0]],
    )
    sds_uuid = str(uuid.uuid4())
    product_code_uuid = str(uuid.uuid4())
    sds = create_sds_v2(
        db=db,
        sds_id=sds_uuid,
        name="1.pdf",
        replaced_name="1.pdf",
        company=company,
        departments=[departments[0]],
        tags=[tags[0]],
        product_codes=[SdsProductCode(product_code=str(i), uuid=product_code_uuid)],
        user=user["user"],
        assessed_at=datetime(2022, 9, 1, 0, 0, tzinfo=timezone.utc).date(),
        supplier_confirmed_at=datetime(2022, 9, 1, 0, 0, tzinfo=timezone.utc).date(),
    )
    db.commit()
    request_body = {
        "PDFのファイル名": filename_column,
        "リスクアセスメント実施日": assessed_at_column,
        "サプライヤーへの確認日": supplier_confirmed_at_column,
        "製品コード": product_code_column,
        "タグ": tag_column,
        "担当部署": department_column,
    }

    base_response = {
        "name_changed_number": 0,
        "risk_assess_date_changed_number": 0,
        "supplier_confirmation_date_changed_number": 0,
        "department_changed_number": 0,
        "tag_changed_number": 0,
        "product_code_changed_number": 0,
    }

    with pytest.raises(ValueError, match=error_message):
        validate_update(db, sds, request_body, base_response, company_id, [], _user)


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
@pytest.mark.parametrize(
    ["filename_column", "assessed_at_column", "supplier_confirmed_at_column", "department_column", "tag_column", "product_code_column", "expected_name_changed_number", "expected_risk_assess_date_changed_number", "expected_supplier_confirmation_date_changed_number", "expected_department_changed_number", "expected_tag_changed_number", "expected_product_code_changed_number"],
    [
      pytest.param("0.pdf", "2022-09-01", "2022-09-01", "開発部門0", "タグ0", "0", 0, 0, 0, 0, 0 ,0, id="no change"),
      pytest.param("updated.pdf", "2024-09-01", "2024-09-01", "開発部門1", "タグ1", "1", 1, 1, 1, 1, 1 ,1, id="all change"),
      pytest.param("updated.pdf", "2022-09-01", "2022-09-01", "開発部門0", "タグ0", "0", 1, 0, 0, 0, 0 ,0, id="file name change"),
      pytest.param("0.pdf", "2024-09-01", "2022-09-01", "開発部門0", "タグ0", "0", 0, 1, 0, 0, 0 ,0, id="risk assess date change"),
      pytest.param("0.pdf", "2024/9/1", "2022-09-01", "開発部門0", "タグ0", "0", 0, 1, 0, 0, 0 ,0, id="risk assess date change with slash"),
      pytest.param("0.pdf", "", "2022-09-01", "開発部門0", "タグ0", "0", 0, 1, 0, 0, 0 ,0, id="risk assess date change as empty"),
      pytest.param("0.pdf", "2022-09-01", "2024-09-01", "開発部門0", "タグ0", "0", 0, 0, 1, 0, 0 ,0, id="supplier confirmation date change"),
      pytest.param("0.pdf", "2022-09-01", "2024/9/1", "開発部門0", "タグ0", "0", 0, 0, 1, 0, 0 ,0, id="supplier confirmation date change with slash"),
      pytest.param("0.pdf", "2022-09-01", "", "開発部門0", "タグ0", "0", 0, 0, 1, 0, 0 ,0, id="supplier confirmation date change as empty"),
      pytest.param("0.pdf", "2022-09-01", "2022-09-01", "開発部門1", "タグ0", "0", 0, 0, 0, 1, 0 ,0, id="department change"),
      pytest.param("0.pdf", "2022-09-01", "2022-09-01", "", "タグ0", "0", 0, 0, 0, 1, 0 ,0, id="department change as empty"),
      pytest.param("0.pdf", "2022-09-01", "2022-09-01", "開発部門0,開発部門1", "タグ0", "0", 0, 0, 0, 1, 0 ,0, id="add department"),
      pytest.param("0.pdf", "2022-09-01", "2022-09-01", "開発部門0", "タグ1", "0", 0, 0, 0, 0, 1 ,0, id="tag change"),
      pytest.param("0.pdf", "2022-09-01", "2022-09-01", "開発部門0", "", "0", 0, 0, 0, 0, 1 ,0, id="tag change as empty"),
      pytest.param("0.pdf", "2022-09-01", "2022-09-01", "開発部門0", "タグ0,タグ1,タグ2", "0", 0, 0, 0, 0, 1 ,0, id="add tag"),
      pytest.param("0.pdf", "2022-09-01", "2022-09-01", "開発部門0", "タグ0", "1", 0, 0, 0, 0, 0 ,1, id="product code change"),
      pytest.param("0.pdf", "2022-09-01", "2022-09-01", "開発部門0", "タグ0", "", 0, 0, 0, 0, 0 ,1, id="product code change as empty"),
      pytest.param("0.pdf", "2022-09-01", "2022-09-01", "開発部門0", "タグ0", "0,1,2", 0, 0, 0, 0, 0 ,1, id="add product code"),
    ],
)
def test_validate_update_success_pattern(
    client: TestClient,
    teardown_before_test,
    db: Session,
    teardown,
    filename_column,
    assessed_at_column,
    supplier_confirmed_at_column,
    product_code_column,
    tag_column,
    department_column,
    expected_name_changed_number,
    expected_risk_assess_date_changed_number,
    expected_supplier_confirmation_date_changed_number,
    expected_department_changed_number,
    expected_tag_changed_number,
    expected_product_code_changed_number,
):
    company_id = str(uuid.uuid4())
    user_id = str(uuid.uuid4())
    company = create_company_v2(db=db, plan_id=PlanId.PAID_UNLIMITED, active_features=[CompanyFeatureId.MANAGE_USER_PERMISSION.value], company_id=company_id)
    departments = []
    tags = []
    for i in range(10):
        department = create_department_v2(db=db, company_id=company_id, name=f"開発部門{i}")
        departments.append(department)

        tag = create_tag_v2(db=db, company_id=company_id, name=f"タグ{i}")
        tags.append(tag)
    
    user = create_user_v2(
        db=db,
        client=client,
        user_id=user_id,
        company_id=company_id,
        departments=[departments[0],departments[1]],
        role_id=RoleId.USER_ADMIN,
    )
    _user = User(
        uuid=user_id,
        company_id=company_id,
        role_id=RoleId.USER_ADMIN,
        departments=[departments[0],departments[1]],
    )
    sds_uuid = str(uuid.uuid4())
    product_code_uuid = str(uuid.uuid4())
    sds = create_sds_v2(
        db=db,
        sds_id=sds_uuid,
        name="0.pdf",
        replaced_name="0.pdf",
        company=company,
        departments=[departments[0]],
        tags=[tags[0]],
        product_codes=[SdsProductCode(product_code="0", uuid=product_code_uuid)],
        user=user["user"],
        assessed_at=datetime(2022, 9, 1, 0, 0, tzinfo=timezone.utc).date(),
        supplier_confirmed_at=datetime(2022, 9, 1, 0, 0, tzinfo=timezone.utc).date(),
    )
    db.commit()
    sds.departments = [departments[0]]
    sds.tags = [tags[0]]
    sds.product_codes = [SdsProductCode(product_code="0", uuid=product_code_uuid)]
    request_body = {
        "pdfName": filename_column,
        "riskAssessDate": assessed_at_column,
        "supplierConfirmationDate": supplier_confirmed_at_column,
        "productCode": product_code_column,
        "tag": tag_column,
        "department": department_column,
    }

    base_response = {
        "name_changed_number": 0,
        "risk_assess_date_changed_number": 0,
        "supplier_confirmation_date_changed_number": 0,
        "department_changed_number": 0,
        "tag_changed_number": 0,
        "product_code_changed_number": 0,
    }

    validate_update(db, sds, request_body, base_response, company_id, [], _user)
    assert base_response["name_changed_number"] == expected_name_changed_number
    assert base_response["risk_assess_date_changed_number"] == expected_risk_assess_date_changed_number
    assert base_response["supplier_confirmation_date_changed_number"] == expected_supplier_confirmation_date_changed_number
    assert base_response["department_changed_number"] == expected_department_changed_number
    assert base_response["tag_changed_number"] == expected_tag_changed_number
    assert base_response["product_code_changed_number"] == expected_product_code_changed_number


@pytest.mark.freeze_time(datetime(2022, 9, 10, 20, 0, tzinfo=timezone.utc))
@pytest.mark.parametrize(
    ["filename_column", "assessed_at_column", "supplier_confirmed_at_column", "department_column", "tag_column", "product_code_column"],
    [
      pytest.param("0.pdf", "2022-09-01", "2022-09-01", "開発部門0", "タグ0", "0", id="no change"),
      pytest.param("updated.pdf", "2024-09-01", "2024-09-01", "開発部門1", "タグ1", "1", id="all change"),
      pytest.param("updated.pdf", "2022-09-01", "2022-09-01", "開発部門0", "タグ0", "0", id="file name change"),
      pytest.param("0.pdf", "2024-09-01", "2022-09-01", "開発部門0", "タグ0", "0", id="risk assess date change"),
      pytest.param("0.pdf", "2024/9/1", "2022-09-01", "開発部門0", "タグ0", "0", id="risk assess date change with slash"),
      pytest.param("0.pdf", "", "2022-09-01", "開発部門0", "タグ0", "0", id="risk assess date change as empty"),
      pytest.param("0.pdf", "2022-09-01", "2024-09-01", "開発部門0", "タグ0", "0", id="supplier confirmation date change"),
      pytest.param("0.pdf", "2022-09-01", "2024/9/1", "開発部門0", "タグ0", "0", id="supplier confirmation date change with slash"),
      pytest.param("0.pdf", "2022-09-01", "", "開発部門0", "タグ0", "0", id="supplier confirmation date change as empty"),
      pytest.param("0.pdf", "2022-09-01", "2022-09-01", "開発部門1", "タグ0", "0", id="department change"),
      pytest.param("0.pdf", "2022-09-01", "2022-09-01", "", "タグ0", "0", id="department change as empty"),
      pytest.param("0.pdf", "2022-09-01", "2022-09-01", "開発部門0,開発部門1", "タグ0", "0", id="add department"),
      pytest.param("0.pdf", "2022-09-01", "2022-09-01", "開発部門0", "タグ1", "0", id="tag change"),
      pytest.param("0.pdf", "2022-09-01", "2022-09-01", "開発部門0", "", "0", id="tag change as empty"),
      pytest.param("0.pdf", "2022-09-01", "2022-09-01", "開発部門0", "タグ0,タグ1,タグ2", "0", id="add tag"),
      pytest.param("0.pdf", "2022-09-01", "2022-09-01", "開発部門0", "タグ0", "1", id="product code change"),
      pytest.param("0.pdf", "2022-09-01", "2022-09-01", "開発部門0", "タグ0", "", id="product code change as empty"),
      pytest.param("0.pdf", "2022-09-01", "2022-09-01", "開発部門0", "タグ0", "0,1,2", id="add product code"),
    ],
)
def test_process_sds_updates_pattern(
    client: TestClient,
    teardown_before_test,
    db: Session,
    teardown,
    filename_column,
    assessed_at_column,
    supplier_confirmed_at_column,
    product_code_column,
    tag_column,
    department_column,
):
    company_id = str(uuid.uuid4())
    user_id = str(uuid.uuid4())
    company = create_company_v2(db=db, plan_id=PlanId.PAID_UNLIMITED, active_features=[CompanyFeatureId.MANAGE_USER_PERMISSION.value], company_id=company_id)
    departments = []
    tags = []
    for i in range(10):
        department = create_department_v2(db=db, company_id=company_id, name=f"開発部門{i}")
        departments.append(department)

        tag = create_tag_v2(db=db, company_id=company_id, name=f"タグ{i}")
        tags.append(tag)
    
    user = create_user_v2(
        db=db,
        client=client,
        user_id=user_id,
        company_id=company_id,
        departments=[departments[0],departments[1]],
        role_id=RoleId.USER_ADMIN,
    )

    sds_uuid = str(uuid.uuid4())
    product_code_uuid = str(uuid.uuid4())
    sds = create_sds_v2(
        db=db,
        sds_id=sds_uuid,
        name="0.pdf",
        replaced_name="0.pdf",
        company=company,
        departments=[departments[0]],
        tags=[tags[0]],
        product_codes=[SdsProductCode(product_code="0", uuid=product_code_uuid)],
        user=user["user"],
        assessed_at=datetime(2022, 9, 1, 0, 0, tzinfo=timezone.utc).date(),
        supplier_confirmed_at=datetime(2022, 9, 1, 0, 0, tzinfo=timezone.utc).date(),
    )
    db.commit()
    sds.departments = [departments[0]]
    sds.tags = [tags[0]]
    sds.product_codes = [SdsProductCode(product_code="0", uuid=product_code_uuid)]
    request_body = {
        "sdsID": sds_uuid,
        "pdfName": filename_column,
        "riskAssessDate": assessed_at_column,
        "supplierConfirmationDate": supplier_confirmed_at_column,
        "productCode": product_code_column,
        "tag": tag_column,
        "department": department_column,
    }

    process_sds_updates(db, request_body, company_id)
    db.commit()
    sds = (
        db.query(Sds)
        .filter(Sds.uuid == sds_uuid)
        .options(joinedload(Sds.departments))
        .options(joinedload(Sds.tags))
        .options(joinedload(Sds.product_codes))
        .first()
    )
    sds.departments = sorted(sds.departments, key=lambda x: x.name)
    sds.tags = sorted(sds.tags, key=lambda x: x.name)
    sds.product_codes = sorted(sds.product_codes, key=lambda x: x.product_code)
    assert sds.name == filename_column

    if assessed_at_column:
        assert sds.assessed_at == datetime.strptime(assessed_at_column, "%Y-%m-%d").date()
    else:
        assert sds.assessed_at == None
    
    if supplier_confirmed_at_column:
        assert sds.supplier_confirmed_at == datetime.strptime(supplier_confirmed_at_column, "%Y-%m-%d").date()
    else:
        assert sds.supplier_confirmed_at == None
    result_department_list = department_column.split(",") if department_column else []
    assert len(sds.departments) == len(result_department_list)
    for i in range(len(result_department_list)):
        assert sds.departments[i].name == result_department_list[i]
    result_tag_list = tag_column.split(",") if tag_column else []
    assert len(sds.tags) == len(result_tag_list)
    for i in range(len(result_tag_list)):
        assert sds.tags[i].name == result_tag_list[i]
    result_product_code_list = product_code_column.split(",") if product_code_column else []
    assert len(sds.product_codes) == len(result_product_code_list)
    for i in range(len(result_product_code_list)):
        assert sds.product_codes[i].product_code == result_product_code_list[i]
