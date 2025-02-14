from app.crud.base import CRUDBase
from app.models.assistant_log_reconfirmation import AssistantLogReconfirmation
from app.schemas.assistant_log_reconfirmation import (
    AssistantLogReconfirmationBase,
)


class CRUDAssistantLogReconfirmation(
    CRUDBase[
        AssistantLogReconfirmation,
        AssistantLogReconfirmationBase,
    ]
):
    pass


assistant_log_reconfirmation = CRUDAssistantLogReconfirmation(
    AssistantLogReconfirmation
)
