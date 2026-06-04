from fastapi import FastAPI
from app.api.users import router as users_router
from app.api.auth import router as auth_router
from app.api.favorites import router as favorites_router
from app.api.properties import router as properties_router
from app.api.inquiries import router as inquiry_router
from fastapi.staticfiles import StaticFiles
from app.api import property_images

app = FastAPI(
    title="UAE Real Estate API"
)

app.include_router(auth_router)
app.include_router(users_router)
app.include_router(properties_router)
app.include_router(inquiry_router)
app.include_router(favorites_router)
app.include_router(property_images.router)

app.mount(
    "/uploads",
    StaticFiles(directory="uploads"),
    name="uploads"
)


@app.get("/")
def home():
    return {"message": "API Running"}





