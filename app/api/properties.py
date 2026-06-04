from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.db.database import get_db

from app.models.property import Property
from app.models.user import User

from app.schemas.property import PropertyCreate
from typing import Optional
from app.core.dependencies import get_current_user

router = APIRouter(
    prefix="/properties",
    tags=["Properties"]
)


@router.post("/")
def create_property(
    property_data: PropertyCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    if current_user.role not in ["agent", "admin"]:
        raise HTTPException(
            status_code=403,
            detail="Only agents can create properties"
        )

    property_obj = Property(
        owner_id=current_user.id,
        **property_data.model_dump()
    )

    db.add(property_obj)

    db.commit()

    db.refresh(property_obj)

    return property_obj


@router.get("/")
def get_properties( # type: ignore
    db: Session = Depends(get_db)
):
    return db.query(Property).all()



@router.get("/{property_id}")
def get_property(
    property_id: int,
    db: Session = Depends(get_db)
):

    property_obj = db.query(Property).filter(
        Property.id == property_id
    ).first()

    if not property_obj:
        raise HTTPException(
            status_code=404,
            detail="Property not found"
        )

    return property_obj



@router.put("/{property_id}")
def update_property(
    property_id: int,
    property_data: PropertyCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    property_obj = db.query(Property).filter(
        Property.id == property_id
    ).first()

    if not property_obj:
        raise HTTPException(
            status_code=404,
            detail="Property not found"
        )

    if (property_obj.owner_id != current_user.id and current_user.role != "admin"): # type: ignore
        raise HTTPException(
            status_code=403,
            detail="Not authorized"
        )

    for key, value in property_data.model_dump().items():
        setattr(property_obj, key, value)

    db.commit()

    db.refresh(property_obj)

    return property_obj



@router.delete("/{property_id}")
def delete_property(
    property_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    property_obj = db.query(Property).filter(
        Property.id == property_id
    ).first()

    if not property_obj:
        raise HTTPException(
            status_code=404,
            detail="Property not found"
        )

    if (property_obj.owner_id != current_user.id and current_user.role != "admin"): # type: ignore
        raise HTTPException(
            status_code=403,
            detail="Not authorized"
        )

    db.delete(property_obj)

    db.commit()

    return {
        "message": "Property deleted"
    }




@router.get("/")
def get_properties(
    city: Optional[str] = None,
    property_type: Optional[str] = None,
    min_price: Optional[float] = None,
    max_price: Optional[float] = None,
    bedrooms: Optional[int] = None,
    db: Session = Depends(get_db)
):

    query = db.query(Property)

    if city:
        query = query.filter(
            Property.city.ilike(f"%{city}%")
        )

    if property_type:
        query = query.filter(
            Property.property_type == property_type
        )

    if min_price:
        query = query.filter(
            Property.price >= min_price
        )

    if max_price:
        query = query.filter(
            Property.price <= max_price
        )

    if bedrooms:
        query = query.filter(
            Property.bedrooms == bedrooms
        )

    return query.all()