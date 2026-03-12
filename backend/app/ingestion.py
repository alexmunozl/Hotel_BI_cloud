import csv
import re
from pathlib import Path
from typing import Any

from sqlalchemy.orm import Session

from app.models import Dataset, DatasetField, StagedRow, Upload


def normalize_dataset_key(filename: str) -> str:
    stem = Path(filename).stem.lower()
    stem = re.sub(r"[^a-z0-9]+", "_", stem).strip("_")
    return stem or "dataset"


def infer_type(values: list[str]) -> str:
    cleaned = [v.strip() for v in values if v and str(v).strip() != ""]
    if not cleaned:
        return "text"

    def is_int(s: str) -> bool:
        return re.fullmatch(r"[-+]?\d+", s) is not None

    def is_float(s: str) -> bool:
        return re.fullmatch(r"[-+]?\d+(\.\d+)?", s) is not None

    def is_date(s: str) -> bool:
        return re.fullmatch(r"\d{4}-\d{2}-\d{2}", s) is not None

    n = len(cleaned)
    if sum(is_date(s) for s in cleaned) / n >= 0.8:
        return "date"
    if sum(is_float(s) for s in cleaned) / n >= 0.8 or sum(is_int(s) for s in cleaned) / n >= 0.8:
        return "number"
    return "text"


def cast_value(v: Any, t: str) -> Any:
    if v is None:
        return None
    s = str(v).strip()
    if s == "":
        return None
    if t == "number":
        try:
            return float(s)
        except Exception:
            return None
    return s


def ensure_dataset(db: Session, dataset_key: str) -> Dataset:
    ds = db.query(Dataset).filter(Dataset.dataset_key == dataset_key).first()
    if ds:
        return ds
    ds = Dataset(dataset_key=dataset_key, display_name=dataset_key.replace("_", " ").title())
    db.add(ds)
    db.commit()
    db.refresh(ds)
    return ds


def ingest_csv_to_staging(db: Session, upload: Upload) -> None:
    p = Path(upload.stored_path)
    dataset_key = normalize_dataset_key(upload.filename)
    ds = ensure_dataset(db, dataset_key)

    with p.open("r", encoding="utf-8", errors="replace", newline="") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames:
            upload.status = "failed"
            upload.meta = {**(upload.meta or {}), "error": "No headers"}
            db.commit()
            return

        headers = [h.strip() for h in reader.fieldnames if h]
        sample, rows = [], []
        for i, row in enumerate(reader):
            rows.append(row)
            if i < 200:
                sample.append(row)
            if i >= 5000:
                break

        inferred = {h: infer_type([(r.get(h) or "").strip() for r in sample]) for h in headers}

        existing = {f.field_name for f in db.query(DatasetField).filter(DatasetField.dataset_id == ds.id).all()}
        for h in headers:
            if h not in existing:
                db.add(DatasetField(dataset_id=ds.id, field_name=h, field_type=inferred[h]))
        db.commit()

        types = {f.field_name: f.field_type for f in db.query(DatasetField).filter(DatasetField.dataset_id == ds.id).all()}

        for idx, row in enumerate(rows):
            data = {k: cast_value(row.get(k), types.get(k, "text")) for k in headers}
            db.add(StagedRow(dataset_id=ds.id, upload_id=upload.id, row_index=idx, data=data))

        upload.status = "processed"
        upload.dataset_key = dataset_key
        upload.meta = {**(upload.meta or {}), "rows_ingested": len(rows), "headers": headers}
        db.commit()
