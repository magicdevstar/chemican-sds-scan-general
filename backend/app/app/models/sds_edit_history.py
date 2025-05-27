from sqlalchemy import Column, Integer, DateTime, String, ForeignKey  # type: ignore
from sqlalchemy.orm import relationship  # type: ignore
from sqlalchemy.ext.declarative import declared_attr  # type: ignore

from app.models.base_model import BaseModel


class SdsEditHistoryDetail(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "sds_edit_history_detail"

    uuid = Column(String, primary_key=True, index=True, nullable=False)
    sds_edit_history_id = Column(
        String, ForeignKey("sds_edit_history.uuid"), nullable=False
    )
    sds_product_id = Column(Integer, ForeignKey("sds_product.id"), nullable=False)
    section = Column(Integer, nullable=False)
    edit_entity = Column(String, nullable=False)
    action = Column(String, nullable=False)
    column_type = Column(String, nullable=False)
    column_name = Column(String, nullable=False)
    column_name_ja = Column(String, nullable=False)
    column_name_en = Column(String, nullable=False)
    before_value = Column(String, nullable=False)
    before_value_ja = Column(String, nullable=False)
    before_value_en = Column(String, nullable=False)
    after_value = Column(String, nullable=False)
    after_value_ja = Column(String, nullable=False)
    after_value_en = Column(String, nullable=False)
    value_prefix = Column(String, nullable=False)
    value_prefix_ja = Column(String, nullable=False)
    value_prefix_en = Column(String, nullable=False)

    sds_edit_history = relationship(
        "SdsEditHistory", back_populates="details", lazy="noload"
    )

    def _locale_to_suffix(self, lang: str):
        if lang == "ja-JP":
            return "_ja"
        elif lang == "en-US":
            return "_en"
        else:
            return "_ja"

    def column_name_from_locale(self, lang: str) -> str:
        value = self.__dict__["column_name" + self._locale_to_suffix(lang)]
        if value is None or value == "":
            return self.column_name
        return value

    def before_value_from_locale(self, lang: str) -> str:
        value = self.__dict__["before_value" + self._locale_to_suffix(lang)]
        if value is None or value == "":
            return self.before_value
        return value

    def after_value_from_locale(self, lang: str) -> str:
        value = self.__dict__["after_value" + self._locale_to_suffix(lang)]
        if value is None or value == "":
            return self.after_value
        return value

    def value_prefix_from_locale(self, lang: str) -> str:
        value = self.__dict__["value_prefix" + self._locale_to_suffix(lang)]
        if value is None or value == "":
            return self.value_prefix
        return value


class SdsEditHistory(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "sds_edit_history"

    uuid = Column(String, primary_key=True, index=True, nullable=False)
    sds_id = Column(String, ForeignKey("sds.uuid"), nullable=False)
    user_id = Column(String, ForeignKey("user.uuid"), nullable=False)
    edited_at = Column(DateTime, nullable=False)

    details = relationship(
        "SdsEditHistoryDetail",
        back_populates="sds_edit_history",
        lazy="joined",
        uselist=True,
        primaryjoin="SdsEditHistory.uuid==SdsEditHistoryDetail.sds_edit_history_id",  # noqa E501
    )
