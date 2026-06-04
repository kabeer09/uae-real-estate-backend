from pydantic import BaseModel


class PropertyCreate(BaseModel):
    title: str
    description: str
    property_type: str
    purpose: str
    city: str
    community: str
    price: float
    bedrooms: int
    bathrooms: int
    area: float


class PropertyResponse(BaseModel):
    id: int
    owner_id: int

    title: str
    description: str

    property_type: str
    purpose: str

    city: str
    community: str

    price: float

    bedrooms: int
    bathrooms: int

    area: float

    model_config = {
        "from_attributes": True
    }