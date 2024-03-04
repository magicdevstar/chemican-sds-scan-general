from pydantic import BaseModel

# Base shared properties
class TagBase(BaseModel):
    name: str

# Properties to receive on Tag creation
class TagCreate(TagBase):
    pass

# Properties to receive on Tag update
class TagUpdate(TagBase):
    pass

# Properties shared by models stored in DB
class TagInDBBase(TagBase):
    id: int

    class Config:
        orm_mode = True

# Properties to return to client
class Tag(TagInDBBase):
    pass

# Properties properties stored in DB
class TagInDB(TagInDBBase):
    pass
