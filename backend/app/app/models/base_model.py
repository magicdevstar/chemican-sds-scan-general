from sqlalchemy import Column, TIMESTAMP
from sqlalchemy.orm import declarative_base
from sqlalchemy.sql import func

Base = declarative_base()

class BaseModel(Base):
    __abstract__ = True

    created_at = Column(
        "created_at",
        TIMESTAMP(timezone=False),
        server_default=func.now(),
        nullable=False,
        comment="登録日時"
    )
    updated_at = Column(
        "updated_at",
        TIMESTAMP(timezone=False),
        server_default=func.now(),
        nullable=False,
        onupdate=func.now(),
        comment="最終更新日時"
    )
