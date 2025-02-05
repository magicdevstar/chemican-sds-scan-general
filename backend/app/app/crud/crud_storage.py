import datetime
from io import BytesIO
from typing import Any

from google.cloud import storage

from app.core.config import settings


def upload(
    filebytes: bytes,
    bucket_name: str = settings.GOOGLE_STORAGE_BUCKET,
    path: str = "path/to/file.pdf",
    metadata={},
    content_type="application/pdf",
) -> None:
    storage_client = storage.Client()
    bucket = storage_client.bucket(bucket_name)

    blob = bucket.blob(path)
    blob.metadata = metadata

    blob.upload_from_file(BytesIO(filebytes), content_type=content_type)

    return


def get_signed_url(
    filepath: str = "path/to/file.pdf",
    filename: str = "timestamp.filename.pdf",
    expiration=3,
    bucket_name: str = settings.GOOGLE_STORAGE_BUCKET,
) -> str:
    storage_client = storage.Client()
    bucket = storage_client.bucket(bucket_name)

    # Cloud Storageから署名付きURLを取得
    blob = bucket.blob(filepath)
    url = blob.generate_signed_url(
        version="v4",
        expiration=datetime.timedelta(minutes=expiration),
        method="GET",
        response_type=f"content-disposition=inline;filename={filename}",
    )
    return url


def put_signed_url(
    metadata: Any,
    filepath: str = "path/to/file.pdf",
    filename: str = "timestamp.filename.pdf",
    content_type: str = "application/pdf",
    bucket_name: str = settings.GOOGLE_STORAGE_BUCKET,
) -> str:
    storage_client = storage.Client()
    bucket = storage_client.bucket(bucket_name)
    # Cloud Storageから署名付きURLを取得
    blob = bucket.blob(filepath)
    url = blob.generate_signed_url(
        version="v4",
        expiration=datetime.timedelta(minutes=3),
        method="PUT",
        response_type=f"content-disposition=inline;filename={filename}",
        headers=metadata,
        content_type=content_type,
    )
    return url


def get_file(
    filepath: str = "path/to/file.pdf",
    bucket_name: str = settings.GOOGLE_STORAGE_BUCKET,
) -> bytes:
    storage_client = storage.Client()
    bucket = storage_client.bucket(bucket_name)

    # Cloud Storageからfileをbytes形式で取得
    blob = bucket.blob(filepath)

    content = blob.download_as_bytes()
    return content
