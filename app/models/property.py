from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from app.db.base_class import Base
from app.models.favorite import Favorite

class Property(Base):
    __tablename__ = "properties"

    id = Column(Integer, primary_key=True, index=True)

    owner_id = Column(
        Integer,
        ForeignKey("users.id")
    )

    title = Column(String, nullable=False)

    description = Column(String)

    property_type = Column(String)

    purpose = Column(String)

    city = Column(String)

    community = Column(String)

    price = Column(Float)

    bedrooms = Column(Integer)

    bathrooms = Column(Integer)

    area = Column(Float)

    owner = relationship("User")

    favorites = relationship("Favorite", backref="property")