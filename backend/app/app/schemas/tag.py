from pydantic import ConfigDict, BaseModel
from datetime import datetime

# Base shared properties
class TagBase(BaseModel):
    company_id: str
    name: str
    color: int = 0

class TagWithSds(BaseModel):
    id: int
    name: str

# Properties to receive on Tag creation
class TagCreate(BaseModel):
    company_id: str
    name: str
    color: int = 0
    pass

# Properties to receive on Tag update
class TagUpdate(TagBase):
    id: int
    pass

class TagNameUpdate(TagBase):
    name: str

# Properties shared by models stored in DB
class TagInDBBase(TagBase):
    created_at: datetime
    updated_at: datetime
    id: int
    model_config = ConfigDict(from_attributes=True)

# Properties to return to client
class Tag(TagInDBBase):
    pass

# Properties properties stored in DB
class TagInDB(TagInDBBase):
    pass

class TagResponse(TagBase):
    pass

class TagUpdateRequest(BaseModel):
    name: str
    color: int

class TagCreateRequest(BaseModel):
    name: str
    color: int