import os

from hubspot import HubSpot
from hubspot.crm.contacts import (PublicObjectSearchRequest,
                                  SimplePublicObjectInput, FilterGroup, Filter)

HUBSPOT_TOKEN = os.getenv("HUBSPOT_TOKEN")
api_client = HubSpot(access_token=HUBSPOT_TOKEN)


def api_search_contact_by_email(mail):
    public_object_search_request = PublicObjectSearchRequest(
        properties=["email", "hs_lead_status"], query=mail
    )
    return api_client.crm.contacts.search_api.do_search(
        public_object_search_request=public_object_search_request
    )

def api_search_contact_utm_by_email(email: str):
    public_object_search_request = PublicObjectSearchRequest(
        filter_groups=[
            FilterGroup(
                filters=[
                    Filter(property_name="email", operator="EQ", value=email)
                ]
            )
        ],
        properties=[
            "email",
            "utm_source",
            "utm_medium",
            "utm_campaign",
            "utm_term",
            "utm_content"
        ],
        limit=1
    )
    return api_client.crm.contacts.search_api.do_search(
            public_object_search_request=public_object_search_request
    )

def create_new_contact(
    mail, company, phone, firstname, lastname, department, position, service_name
):
    new_contact_properties = {
        "email": mail,
        "company": company,
        "phone": phone,
        "firstname": firstname,
        "lastname": lastname,
        "jobtitle": position,
        "busyo": department,
        "contact_service": service_name,
        "lifecyclestage": "lead",
    }
    simple_public_object_input = SimplePublicObjectInput(
        properties=new_contact_properties
    )
    try:
        return api_client.crm.contacts.basic_api.create(
            simple_public_object_input_for_create=simple_public_object_input
        )
    except Exception as e:
        print(f"Error creating contact: {e}")
        return None


def api_update_contact_status(contact_id, status):
    simple_public_object_input = SimplePublicObjectInput(
        properties={"hs_lead_status": status}
    )
    try:
        return api_client.crm.contacts.basic_api.update(
            contact_id=contact_id,
            simple_public_object_input=simple_public_object_input,
        )
    except Exception as e:
        print(f"Error updating contact status: {e}")
        return None


def api_update_contact_properties(contact_id, properties):
    simple_public_object_input = SimplePublicObjectInput(properties=properties)
    try:
        return api_client.crm.contacts.basic_api.update(
            contact_id=contact_id,
            simple_public_object_input=simple_public_object_input,
        )
    except Exception as e:
        print(f"Error updating contact properties: {e}")
        return None


# プラン変更時に指定のHubSpotのコンタクトプロパティを更新する
def update_contact_due_to_plan_change(contact_id, tenant_id, life_cycle_stage):
    simple_public_object_input = SimplePublicObjectInput(
        properties={
            "lifecyclestage": life_cycle_stage,
            "tenant_id": tenant_id,
        }
    )
    try:
        return api_client.crm.contacts.basic_api.update(
            contact_id=contact_id,
            simple_public_object_input=simple_public_object_input,
        )
    except Exception as e:
        print(f"Error updating contact properties: {e}")
        return None
