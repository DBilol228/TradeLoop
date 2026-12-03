from datetime import datetime, timezone
from typing import Literal
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.database.database import get_db
from app.core.security import get_current_user, require_admin
from app.models.user import User
from app.models.listing import Listing
from app.models.report import Report
from app.schemas.report import ReportCreate, ReportDecision, ReportResponse
from app.services.listing_access import visible_listing

router = APIRouter(tags=['Reports'])

@router.post('/listings/{listing_id}/reports',response_model=ReportResponse,status_code=201)
def create_report(listing_id: int,data: ReportCreate,db: Session=Depends(get_db),user: User=Depends(get_current_user)):
    listing = db.scalar(select(Listing).where(Listing.id==listing_id).with_for_update())
    if listing is None: raise HTTPException(404,detail='Listing not found')
    visible_listing(db, listing_id, user)
    if listing.owner_id==user.id: raise HTTPException(400,detail='Cannot report your own listing')
    if db.scalar(select(Report.id).where(Report.listing_id==listing_id,Report.reporter_id==user.id)):
        raise HTTPException(409,detail='Report already submitted')
    report=Report(listing_id=listing_id,listing_title=listing.title,reporter_id=user.id,reason=data.reason)
    db.add(report);db.commit();db.refresh(report)
    return report

@router.get('/reports/mine',response_model=list[ReportResponse])
def my_reports(limit: int=Query(20,ge=1,le=100),offset: int=Query(0,ge=0),db: Session=Depends(get_db),user: User=Depends(get_current_user)):
    return db.scalars(select(Report).where(Report.reporter_id==user.id).order_by(Report.id.desc()).offset(offset).limit(limit)).all()

@router.get('/admin/reports',response_model=list[ReportResponse])
def admin_reports(status: Literal['pending','resolved','dismissed']|None=None,limit: int=Query(20,ge=1,le=100),offset: int=Query(0,ge=0),db: Session=Depends(get_db),admin: User=Depends(require_admin)):
    query=select(Report)
    if status: query=query.where(Report.status==status)
    return db.scalars(query.order_by(Report.id.desc()).offset(offset).limit(limit)).all()

@router.patch('/admin/reports/{report_id}',response_model=ReportResponse)
def decide_report(report_id: int,data: ReportDecision,db: Session=Depends(get_db),admin: User=Depends(require_admin)):
    report=db.scalar(select(Report).where(Report.id==report_id).with_for_update())
    if report is None: raise HTTPException(404,detail='Report not found')
    if report.status!='pending': raise HTTPException(409,detail='Report already reviewed')
    report.status=data.status;report.response=data.response;report.reviewed_by=admin.id;report.reviewed_at=datetime.now(timezone.utc)
    db.commit();db.refresh(report)
    return report
