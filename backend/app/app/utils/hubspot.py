from app.plugin.hubspot import api_update_contact_properties, api_search_contact_by_email, api_search_contact_utm_by_email
from app.plugin.cloud_logger import CloudLogger
import asyncio

logger = CloudLogger()
async def save_utm_properties_if_first_time(contact: dict, email: str, contact_id: str, utm_values: dict) -> dict:
    """
    utm_source が空欄なら、すべての UTM を保存する。
    更新後の最新 contact を email で再取得して返す。
    """
    try:
        await asyncio.sleep(3)
        search_result = await asyncio.to_thread(api_search_contact_utm_by_email, email)
        if search_result.total == 0:
            logger.info(f"[HubSpot] Contact not found for email={email}")
            return contact

        contact = search_result.results[0]
        contact_props = contact.to_dict().get("properties", {})
        current_utm_source = contact_props.get("utm_source")

        if current_utm_source and current_utm_source.strip() != "":
            return contact  # すでに保存されていればスキップ

        properties_to_update = {
            key: value for key, value in utm_values.items() if value is not None
        }

        if properties_to_update:
            await api_update_contact_properties(contact_id=contact_id, properties=properties_to_update)

        updated_contact_result = api_search_contact_by_email(email)
        return updated_contact_result.results[0] if updated_contact_result.total > 0 else contact

    except Exception as e:
        logger.info(f"[UTM保存失敗] email={email}, contact_id={contact_id}, utm={utm_values}")
        logger.log_exception(e)
        return contact