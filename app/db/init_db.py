from app.db.database import engine

from app.models.user import User
from app.models.property import Property

from app.db.base import Base

Base.metadata.create_all(bind=engine)

print("Database Tables Created")