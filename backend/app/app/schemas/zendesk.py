from pydantic import BaseModel, EmailStr

class TicketCreateRequest(BaseModel):
    name: str
    email: EmailStr
    subject: str
    description: str
    priority: str = "normal"

class TicketCreateResponse(BaseModel):
    ticket_id: int
    message: str