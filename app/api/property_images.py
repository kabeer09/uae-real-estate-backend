from fastapi import APIRouter
from fastapi import UploadFile
from fastapi import File
from fastapi import Depends
from sqlalchemy.orm import Session
import shutil
import uuid

from app.db.database import get_db
from app.models.property_image import PropertyImage

router = APIRouter(
    prefix="/property-images",
    tags=["Property Images"]
)


@router.post("/{property_id}")
def upload_property_image(
    property_id: int,
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):

    filename = f"{uuid.uuid4()}_{file.filename}"

    filepath = f"uploads/{filename}"

    with open(filepath, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    image = PropertyImage(
        property_id=property_id,
        image_url=f"/uploads/{filename}"
    )

    db.add(image)
    db.commit()
    db.refresh(image)

    return image