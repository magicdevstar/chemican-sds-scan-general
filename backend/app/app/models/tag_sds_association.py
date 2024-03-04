from sqlalchemy import Table, Column, ForeignKey, Integer, String
from sqlalchemy.orm import relationship
from .base_model import Base

# Association table for the many-to-many relationship between Tag and Sds
tag_sds_association = Table('tag_sds_association', Base.metadata,
    Column('tag_id', Integer, ForeignKey('tag.id'), primary_key=True),
    Column('sds_id', String, ForeignKey('sds.uuid'), primary_key=True)
)
