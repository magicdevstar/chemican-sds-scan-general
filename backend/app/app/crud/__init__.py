# flake8: noqa
from .crud_assistant_log import assistant_log
from .crud_assistant_log_assort import assistant_log_assort
from .crud_assistant_log_cannot_analysis import assistant_log_cannot_analysis
from .crud_assistant_log_cross_check import assistant_log_cross_check
from .crud_assistant_log_cross_check_comment import assistant_log_cross_check_comment
from .crud_blocked_user import blocked_user
from .crud_company import company
from .crud_company_active_feature import company_active_feature
from .crud_company_custom_export_format import company_custom_export_format
from .crud_company_periodic_export_log import company_periodic_export_log
from .crud_company_periodic_export_setting import company_periodic_export_setting
from .crud_department import department
from .crud_department_user import department_user
from .crud_dynamic_list import dynamic_list
from .crud_dynamic_list_result import dynamic_list_result
from .crud_dynamic_list_version import dynamic_list_version
from .crud_sds import sds
from .crud_sds_assignee import sds_assignee
from .crud_sds_department import sds_department
from .crud_sds_section_updated_by_ai import sds_section_update_by_ai
from .crud_sds_section import sds_section
from .crud_sds_copy_by_hash import sds_copy_by_hash
from .crud_sds_type import sds_type
from .crud_storage import storage
from .crud_tag import tag
from .crud_admin_user import admin_user
from .crud_used_user_token import used_user_token
from .crud_user import user
from .crud_user_reanalysis_comment import user_reanalysis_comment
from .crud_user_search_criteria import user_search_criteria
from .crud_whitelist_ip import whitelist_ip
from .crud_sds_tag import sdsTag
from .crud_sds_product_code import sds_product_code
from .crud_sds_attachment import sds_attachment #noqa
from .crud_bulk_download_log import bulk_download_log
from .crud_sds_edit_history import sds_edit_history #noqa

# For a new basic set of CRUD operations you could just do

# from .base import CRUDBase
# from app.models.item import Item
# from app.schemas.item import ItemCreate, ItemUpdate

# item = CRUDBase[Item, ItemCreate, ItemUpdate](Item)
