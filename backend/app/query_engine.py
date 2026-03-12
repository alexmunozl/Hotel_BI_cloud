from __future__ import annotations

from typing import Any

from sqlalchemy import text
from sqlalchemy.orm import Session

from app.models import Dataset, DatasetField

ALLOWED_AGGS = {"sum", "avg", "min", "max", "count"}


def _fields(db: Session, dataset_id: int) -> set[str]:
    return {f.field_name for f in db.query(DatasetField).filter(DatasetField.dataset_id == dataset_id).all()}


def preview(
    db: Session,
    dataset_key: str,
    dimensions: list[str],
    measures: list[dict[str, Any]],
    filters: list[dict[str, Any]],
    limit: int,
) -> list[dict[str, Any]]:
    ds = db.query(Dataset).filter(Dataset.dataset_key == dataset_key).first()
    if not ds:
        return []
    allowed = _fields(db, ds.id)

    dims = [d for d in dimensions if d in allowed]
    safe_measures = []
    for m in measures:
        field = str(m.get("field", "")).strip()
        agg = str(m.get("agg", "")).lower().strip()
        if agg not in ALLOWED_AGGS:
            continue
        if agg != "count" and field not in allowed:
            continue
        safe_measures.append({"field": field, "agg": agg, "as": m.get("as") or f"{agg}_{field or 'rows'}"})

    select_parts, group_parts = [], []
    params: dict[str, Any] = {"dataset_id": ds.id, "limit": max(1, min(int(limit), 2000))}

    for d in dims:
        params[f"dim_{d}"] = d
        select_parts.append(f"(data ->> :dim_{d}) AS \"{d}\"")
        group_parts.append(f"(data ->> :dim_{d})")

    for i, m in enumerate(safe_measures):
        agg = m["agg"]
        alias = f"m_{i}"
        as_name = m["as"]
        if agg == "count":
            select_parts.append(f"COUNT(*) AS \"{as_name}\"")
        else:
            params[f"{alias}_field"] = m["field"]
            select_parts.append(
                f"{agg.upper()}(NULLIF((data ->> :{alias}_field), '')::numeric) AS \"{as_name}\""
            )

    if not select_parts:
        select_parts = ['data AS "row"']

    where = ["dataset_id = :dataset_id"]
    sql = f'''
    SELECT {", ".join(select_parts)}
    FROM staged_rows
    WHERE {" AND ".join(where)}
    {"GROUP BY " + ", ".join(group_parts) if group_parts and safe_measures else ""}
    LIMIT :limit
    '''
    return [dict(r) for r in db.execute(text(sql), params).mappings().all()]
