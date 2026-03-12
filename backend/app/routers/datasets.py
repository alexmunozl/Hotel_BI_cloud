from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db import get_db
from app.models import Dataset, DatasetField
from app.rbac import get_current_user

router = APIRouter()

@router.get("/")
def list_datasets(db: Session = Depends(get_db), _=Depends(get_current_user)):
    rows = db.query(Dataset).order_by(Dataset.created_at.desc()).all()
    return [{"id": d.id, "dataset_key": d.dataset_key, "display_name": d.display_name} for d in rows]

@router.get("/{dataset_key}/fields")
def fields(dataset_key: str, db: Session = Depends(get_db), _=Depends(get_current_user)):
    ds = db.query(Dataset).filter(Dataset.dataset_key == dataset_key).first()
    if not ds:
        return []
    rows = db.query(DatasetField).filter(DatasetField.dataset_id == ds.id).order_by(DatasetField.field_name).all()
    return [{"id": r.id, "dataset_id": r.dataset_id, "field_name": r.field_name, "field_type": r.field_type} for r in rows]
