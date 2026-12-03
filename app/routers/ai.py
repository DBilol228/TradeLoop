from datetime import datetime, timedelta, timezone
from typing import Literal
from fastapi import APIRouter, Depends, File, Form, HTTPException, Query, UploadFile
from fastapi.concurrency import run_in_threadpool
from sqlalchemy import func, select
from sqlalchemy.orm import Session
from app.core.security import get_current_user, require_admin
from app.database.database import get_db
from app.models.ai_usage import AIUsage
from app.schemas.ai import AISearchRequest, AISearchResponse, ListingDraft
from app.services.ai_features import image_data_url, listing_draft, semantic_search

router = APIRouter(tags=["AI features"])


@router.post("/ai/search", response_model=AISearchResponse)
def search(data: AISearchRequest, db: Session = Depends(get_db), user=Depends(get_current_user)):
    return semantic_search(db, user, data)


@router.post("/ai/listing-draft", response_model=ListingDraft)
async def draft(files: list[UploadFile] = File(...), language: Literal["ru", "en", "tg"] = Form("ru"),
                db: Session = Depends(get_db), user=Depends(get_current_user)):
    try:
        if not 1 <= len(files) <= 3:
            raise HTTPException(422, detail="Choose 1 to 3 photos")
        images = []
        for file in files:
            raw = await file.read(5 * 1024 * 1024 + 1)
            images.append(await run_in_threadpool(image_data_url, raw))
        return await run_in_threadpool(listing_draft, db, user, images, language)
    finally:
        for file in files:
            await file.close()


@router.get("/admin/ai-usage")
def usage(days: int = Query(30, ge=1, le=365), limit: int = Query(20, ge=1, le=100),
          offset: int = Query(0, ge=0), db: Session = Depends(get_db), admin=Depends(require_admin)):
    since = datetime.now(timezone.utc) - timedelta(days=days)
    where = AIUsage.created_at >= since
    columns = (func.count(AIUsage.id).label("requests"),
        func.sum(AIUsage.prompt_tokens).label("prompt_tokens"),
        func.sum(AIUsage.completion_tokens).label("completion_tokens"),
        func.sum(AIUsage.estimated_cost_usd).label("estimated_cost_usd"),
        func.count(AIUsage.estimated_cost_usd).label("priced_requests"),
        func.count(AIUsage.id).filter(AIUsage.status == "error").label("errors"))
    totals = dict(db.execute(select(*columns).where(where)).mappings().one())
    grouped = [dict(row) for row in db.execute(select(AIUsage.model, AIUsage.operation, *columns)
        .where(where).group_by(AIUsage.model, AIUsage.operation).order_by(AIUsage.model, AIUsage.operation)).mappings()]
    records = db.scalars(select(AIUsage).where(where).order_by(AIUsage.id.desc()).limit(limit).offset(offset)).all()
    return {"days": days, "totals": totals, "groups": grouped,
        "actual_billed_usd": None, "cost_kind": "estimate", "limit": limit, "offset": offset,
        "records": [{c.name: getattr(row, c.name) for c in AIUsage.__table__.columns} for row in records]}
