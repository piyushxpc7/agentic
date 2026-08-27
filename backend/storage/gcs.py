"""GCS abstraction. Falls back to local filesystem emulation when
USE_LOCAL_EMULATION=true, so the POC runs without real GCP credentials.

Paths are deterministic: {model_id}/{category}/{relative_path} -- this keeps
node writes idempotent (re-running a node overwrites the same object rather
than creating duplicates).
"""
import os
import shutil
from backend.config import settings


def _local_root() -> str:
    root = os.path.join(settings.LOCAL_STORAGE_ROOT, "gcs", settings.GCS_BUCKET)
    os.makedirs(root, exist_ok=True)
    return root


def object_uri(model_id: str, category: str, relative_path: str) -> str:
    key = f"{model_id}/{category}/{relative_path}".replace("\\", "/")
    return f"gs://{settings.GCS_BUCKET}/{key}"


def upload_bytes(model_id: str, category: str, relative_path: str, data: bytes) -> str:
    key = f"{model_id}/{category}/{relative_path}".replace("\\", "/")
    if settings.USE_LOCAL_EMULATION:
        dest = os.path.join(_local_root(), key)
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        with open(dest, "wb") as f:
            f.write(data)
        return object_uri(model_id, category, relative_path)
    else:
        from google.cloud import storage

        client = storage.Client(project=settings.GCP_PROJECT_ID)
        bucket = client.bucket(settings.GCS_BUCKET)
        blob = bucket.blob(key)
        blob.upload_from_string(data)
        return object_uri(model_id, category, relative_path)


def upload_text(model_id: str, category: str, relative_path: str, text: str) -> str:
    return upload_bytes(model_id, category, relative_path, text.encode("utf-8"))


def read_text(uri: str) -> str:
    if settings.USE_LOCAL_EMULATION:
        key = uri.replace(f"gs://{settings.GCS_BUCKET}/", "")
        path = os.path.join(_local_root(), key)
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    else:
        from google.cloud import storage

        client = storage.Client(project=settings.GCP_PROJECT_ID)
        key = uri.replace(f"gs://{settings.GCS_BUCKET}/", "")
        blob = client.bucket(settings.GCS_BUCKET).blob(key)
        return blob.download_as_text()


def clear_model_prefix(model_id: str) -> None:
    """Used only for local dev resets; keeps re-runs from mixing artifacts."""
    if settings.USE_LOCAL_EMULATION:
        path = os.path.join(_local_root(), model_id)
        if os.path.isdir(path):
            shutil.rmtree(path)
