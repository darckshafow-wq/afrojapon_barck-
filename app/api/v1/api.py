from fastapi import APIRouter
from app.api.v1.endpoints import auth, articles, partners, places, users, ads

api_router = APIRouter()

@api_router.get("/", tags=["Health"])
def api_v1_root():
    return {"status": "AfroJapon API v1 is running"}

api_router.include_router(auth.router, prefix="/auth", tags=["Authentication"])
api_router.include_router(articles.router, prefix="/articles", tags=["Articles"])
api_router.include_router(partners.router, prefix="/partners", tags=["Partners"])
api_router.include_router(places.router, prefix="/places", tags=["Places"])
api_router.include_router(users.router, prefix="/users", tags=["Users"])
api_router.include_router(ads.router, prefix="/ads", tags=["Ads"])
