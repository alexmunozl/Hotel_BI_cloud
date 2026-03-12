from pathlib import Path
from uuid import uuid4

from fastapi import APIRouter, Depends, File, HTTPException, UploadFile
from sqlalchemy.orm import Session

from app.db import get_db
from app.ingestion import ingest_csv_to_staging
from app.models import Upload
from app.rbac import get_current_user

router = APIRouter()
STORAGE = Path("storage/uploads")
STORAGE.mkdir(parents=True, exist_ok=True)

@router.get("/")
def list_uploads(db: Session = Depends(get_db), _=Depends(get_current_user)):
    rows = db.query(Upload).order_by(Upload.uploaded_at.desc()).limit(200).all()
    return [{
        "id": r.id,
        "filename": r.filename,
        "stored_path": r.stored_path,
        "uploaded_at": r.uploaded_at.isoformat(),
        "source": r.source,
        "status": r.status,
        "dataset_key": r.dataset_key,
        "meta": r.meta,
    } for r in rows]

@router.post("/manual")
async def upload_manual(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    if not file.filename.lower().endswith(".csv"):
        raise HTTPException(status_code=400, detail="Only CSV supported")
    safe = f"{uuid4().hex}_{file.filename}"
    path = STORAGE / safe
    content = await file.read()
    path.write_bytes(content)

    rec = Upload(
        filename=file.filename,
        stored_path=str(path),
        uploaded_by_user_id=user.id,
        source="manual",
        status="received",
        meta={"size_bytes": len(content)}
    )
    db.add(rec); db.commit(); db.refresh(rec)

    ingest_csv_to_staging(db, rec)
    return {"ok": True, "upload_id": rec.id, "dataset_key": rec.dataset_key}
