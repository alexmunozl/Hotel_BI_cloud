from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db import get_db
from app.query_engine import preview
from app.rbac import get_current_user
from app.schemas import ReportPreviewRequest

router = APIRouter()

@router.post("/preview")
def report_preview(payload: ReportPreviewRequest, db: Session = Depends(get_db), _=Depends(get_current_user)):
    rows = preview(db, payload.dataset_key, payload.dimensions, payload.measures, payload.filters, payload.limit)
    return {"rows": rows, "count": len(rows)}
