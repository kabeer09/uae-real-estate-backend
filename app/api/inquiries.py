from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.inquiry import Inquiry
from app.models.property import Property
from app.models.user import User

from app.schemas.inquiry import InquiryCreate, InquiryStatusUpdate
from app.core.dependencies import get_current_user

router = APIRouter(
    prefix="/inquiries",
    tags=["Inquiries"]
)


# Create Inquiry
@router.post("/")
def create_inquiry(
    inquiry: InquiryCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    property_obj = db.query(Property).filter(
        Property.id == inquiry.property_id
    ).first()

    if not property_obj:
        raise HTTPException(
            status_code=404,
            detail="Property not found"
        )

    new_inquiry = Inquiry(
        buyer_id=current_user.id,
        agent_id=property_obj.owner_id,
        property_id=property_obj.id,
        buyer_name=current_user.name,
        buyer_email=current_user.email,
        buyer_phone=inquiry.buyer_phone,
        message=inquiry.message
    )

    db.add(new_inquiry)
    db.commit()
    db.refresh(new_inquiry)

    return new_inquiry


# Get My Inquiries
@router.get("/")
def get_my_inquiries(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return db.query(Inquiry).filter(
        Inquiry.buyer_id == current_user.id
    ).all()


# Get Agent Leads
@router.get("/agent")
def get_agent_leads(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return db.query(Inquiry).filter(
        Inquiry.agent_id == current_user.id
    ).all()


# Update Inquiry Status
@router.put("/{inquiry_id}/status")
def update_status(
    inquiry_id: int,
    data: InquiryStatusUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    lead = db.query(Inquiry).filter(
        Inquiry.id == inquiry_id,
        Inquiry.agent_id == current_user.id
    ).first()

    if not lead:
        raise HTTPException(
            status_code=404,
            detail="Inquiry not found"
        )

    # Optional: Restrict status updates to agents only
    if hasattr(current_user, "role") and current_user.role != "agent": # type: ignore
        raise HTTPException(
            status_code=403,
            detail="Only agents can update inquiry status"
        )

    lead.status = data.status # type: ignore

    db.commit()
    db.refresh(lead)

    return lead







   