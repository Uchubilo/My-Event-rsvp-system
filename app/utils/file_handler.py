import os
from uuid import uuid4
from pathlib import Path
from typing import Optional
from fastapi import UploadFile

UPLOAD_DIR = Path(os.getenv("UPLOAD_DIR", "uploads")).resolve()

def ensure_upload_dir():
    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

def save_upload(file: UploadFile | None) -> Optional[str]:
    if file is None:
        return None
    ensure_upload_dir()
    ext = Path(file.filename).suffix if file.filename else ""
    safe_name = f"{uuid4().hex}{ext}"
    dest = UPLOAD_DIR / safe_name
    with dest.open("wb") as f:
        f.write(file.file.read())
    return str(dest)
