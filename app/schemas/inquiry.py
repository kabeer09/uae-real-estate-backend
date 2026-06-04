from pydantic import BaseModel


class InquiryCreate(BaseModel):
    property_id: int
    buyer_phone: str | None = None
    message: str


class InquiryStatusUpdate(BaseModel):
    status: str