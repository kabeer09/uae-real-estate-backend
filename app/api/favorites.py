from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.favorite import Favorite
from app.models.property import Property
from app.models.user import User

from app.schemas.favorite import FavoriteCreate
from app.core.dependencies import get_current_user

router = APIRouter(
    prefix="/favorites",
    tags=["Favorites"]
)

#❤️ Add Favorite

@router.post("/")
def add_favorite(
    data: FavoriteCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    property_obj = db.query(Property).filter(
        Property.id == data.property_id
    ).first()

    if not property_obj:
        raise HTTPException(status_code=404, detail="Property not found")

    exists = db.query(Favorite).filter(
        Favorite.user_id == current_user.id,
        Favorite.property_id == data.property_id
    ).first()

    if exists:
        return {"message": "Already in favorites"}

    fav = Favorite(
        user_id=current_user.id,
        property_id=data.property_id
    )

    db.add(fav)
    db.commit()
    db.refresh(fav)

    return {"message": "Added to favorites"}

#💔 Remove Favorite

@router.delete("/{property_id}")
def remove_favorite(
    property_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    fav = db.query(Favorite).filter(
        Favorite.user_id == current_user.id,
        Favorite.property_id == property_id
    ).first()

    if not fav:
        raise HTTPException(status_code=404, detail="Not found")

    db.delete(fav)
    db.commit()

    return {"message": "Removed from favorites"}


#Get My Favorites


@router.get("/")
def get_favorites(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    favorites = db.query(Favorite).filter(
        Favorite.user_id == current_user.id
    ).all()

    return favorites