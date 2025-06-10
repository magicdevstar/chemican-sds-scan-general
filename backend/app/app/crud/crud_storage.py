from io import BytesIO
from typing import Any
import os
import random
import datetime
import urllib.parse
import zipfile
import re
import shutil
import tempfile
import time
import uuid

from google.cloud import storage
from google.cloud.storage import transfer_manager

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


def get_signed_url(filepath, bucket_name, expiration):
    storage_client = storage.Client()
    bucket = storage_client.bucket(bucket_name)
    blob = bucket.blob(filepath)
    # Cloud Storageから署名付きURLを取得
    url = blob.generate_signed_url(
        version="v4",
        expiration=datetime.timedelta(minutes=expiration),
        method="GET",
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


def upload_to_bucket(bucket_name, source_file_name, destination_blob_name):  
    storage_client = storage.Client()  
    bucket = storage_client.bucket(bucket_name)  
    blob = bucket.blob(destination_blob_name)  

    blob.upload_from_filename(source_file_name)

    return True

def delete_blob(bucket_name, blob_name):  
    storage_client = storage.Client()  
    bucket = storage_client.bucket(bucket_name)  
    blob = bucket.blob(blob_name)  
    blob.delete()  

def create_zip_file(directory, zip_filename):
    name_count = {}

    with zipfile.ZipFile(zip_filename, 'w', zipfile.ZIP_DEFLATED, strict_timestamps=False) as zipf:
        for root, _, files in os.walk(directory):
            for file in files:
                if file != os.path.basename(zip_filename):
                    file_path = os.path.join(root, file)
                    encoded_file_name = file.encode('utf-8', 'ignore').decode('utf-8')
                    base_name  = re.sub(r'^\d+\.', '', encoded_file_name)


                    if base_name in name_count:
                        count = name_count[base_name]
                        name, ext = os.path.splitext(base_name)
                        new_name = f"{name} ({count}){ext}"
                        name_count[base_name] += 1
                        zip_name = new_name
                    else:
                        name_count[base_name] = 1
                        zip_name = base_name

                    zipf.write(file_path, zip_name)

def test_create_zip_file(directory, zip_filename):
    included_files = []
    error_files = []
    with zipfile.ZipFile(zip_filename, 'w', zipfile.ZIP_DEFLATED, strict_timestamps=False) as zipf:
        for root, _, files in os.walk(directory):
            for file in files:
                if file != os.path.basename(zip_filename):
                    try:
                        file_path = os.path.join(root, file)
                        encoded_file_name = file.encode('utf-8', 'ignore').decode('utf-8')
                        zipf.write(file_path, encoded_file_name)
                        included_files.append(file)
                    except Exception as e:
                        error_files.append((f'replaced_name:{file},error:{e}'))
                else:
                    error_files.append((f'replaced_name:{file},error:condition error'))
    return included_files, error_files

def download_bulk(
    bucket_name: str = settings.GOOGLE_STORAGE_BUCKET,
    file_path_list: str = [],
    destination_directory: str = "path/to/destination",
) -> list:
    """
    Download files from Google Cloud Storage to a local directory.
    https://cloud.google.com/storage/docs/samples/storage-transfer-manager-download-many?hl=en

    :param bucket_name: The name of the Google Cloud Storage bucket.
    :param file_path_list: List of file paths in the storage.
    :param destination_directory: The local directory where files will be downloaded.

    :return: A list of results corresponding to, in order, each item in the input list.
    If an exception was received, it will be the result for that operation.
    Otherwise, the return value from the successful download method is used (which will be None).
    """
    storage_client = storage.Client()  
    bucket = storage_client.bucket(bucket_name)

    results = transfer_manager.download_many_to_path(
        bucket,
        blob_names=file_path_list,
        destination_directory=destination_directory,
        max_workers=8,
    )
    return results
