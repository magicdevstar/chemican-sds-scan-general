from app.core.config import settings
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session


def test_get_company_sdses_success_with_tag_id(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    create_company_tags,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses?keyword_list=123-111-4444&has_product=true&has_section1=false&has_section2=false&has_section3=true&has_section8=false&has_section8_acgih=false&has_section8_jsoh=false&has_section8_dnel_dmel=false&has_section9=false&has_section14=false&has_section15=false&has_user_reanalysis_comment=true&tag_id_list={create_company_tags[0].id}",  # noqa
        headers=normal_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert len(response["sdses"]) == 1


def test_get_company_sdses_success_with_zero_results(
    client: TestClient,
    teardown_before_test,
    create_company,
    create_user,
    create_sds_assort,
    create_company_tags,
    normal_user_token_headers,
    db: Session,
    teardown,
) -> None:
    r = client.get(
        f"{settings.API_SERVER_PATH_PREFIX}/companies/{create_company.uuid}/sdses?keyword_list=123-111-4444&has_product=true&has_section1=false&has_section2=false&has_section3=true&has_section8=false&has_section8_acgih=false&has_section8_jsoh=false&has_section8_dnel_dmel=false&has_section9=false&has_section14=false&has_section15=false&has_user_reanalysis_comment=true&tag_id_list=0",  # noqa
        headers=normal_user_token_headers,
    )
    response = r.json()

    assert r.status_code == 200
    assert len(response["sdses"]) == 0
