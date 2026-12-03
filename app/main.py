from fastapi import FastAPI
from fastapi.responses import FileResponse
from pathlib import Path
from app.routers.auth import router as auth_router
from app.routers.categories import router as categories_router
from app.routers.listings import router as listings_router
from app.routers.users import router as users_router
from app.routers.favorites import router as favorites_router
from app.routers.notifications import router as notifications_router
from app.routers.trades import router as trades_router
from app.routers.matches import router as matches_router
from app.routers.admin import router as admin_router
from app.routers.products import router as products_router
from app.routers.vehicles import router as vehicles_router
from app.routers.properties import router as properties_router
from fastapi.staticfiles import StaticFiles
from app.services.uploads import MEDIA_DIR
from app.routers.assistant import router as assistant_router
from app.routers.account import router as account_router
from app.routers.messages import router as messages_router
from app.routers.reviews import router as reviews_router

app = FastAPI(title="TradeLoop")

app.include_router(auth_router)
app.include_router(categories_router)
app.include_router(listings_router)
app.include_router(users_router)
app.include_router(favorites_router)
app.include_router(notifications_router)
app.include_router(trades_router)
app.include_router(matches_router)
app.include_router(admin_router)
app.include_router(products_router)
app.include_router(vehicles_router)
app.include_router(properties_router)
app.include_router(assistant_router)
app.include_router(account_router)
app.include_router(messages_router)
app.include_router(reviews_router)

MEDIA_DIR.mkdir(parents=True, exist_ok=True)
app.mount("/media", StaticFiles(directory=MEDIA_DIR), name="media")

STATIC_DIR = Path(__file__).resolve().parent / "static"
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

@app.get("/", include_in_schema=False)
def homepage():
    return FileResponse(STATIC_DIR / "index.html")

from app.routers.reports import router as reports_router
app.include_router(reports_router)
from app.routers.disputes import router as disputes_router
app.include_router(disputes_router)
from app.routers.ai import router as ai_router
app.include_router(ai_router)
