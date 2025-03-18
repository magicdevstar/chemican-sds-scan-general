import os
import random
import re
import shutil
import tempfile
import time
import uuid
import zipfile
import asyncio  
from typing import Callable, Any 

from google.cloud import storage  
from datetime import datetime, timedelta  
from app.plugin.aws import send_email
from app.plugin.cloud_logger import CloudLogger
from fastapi import APIRouter, Depends, HTTPException
from app.plugin.cloud_logger import CloudLogger
from app.utils.translator import Translator


cloud_logger = CloudLogger()


async def delay(  
    func: Callable[..., Any],  
    *args: Any,  
    timeout: int = 1,  
    **kwargs: Any  
) -> None:  
    """  
    Delays the execution of a function by a specified timeout.  
    
    Args:  
        func (Callable[..., Any]): The function to call after the delay.  
        *args: Positional arguments to pass to the function.  
        timeout (int): Timeout in seconds before calling the function.  
        **kwargs: Keyword arguments to pass to the function.  
    """  
    await asyncio.sleep(timeout)  
    
    if asyncio.iscoroutinefunction(func):  
        try:  
            await func(*args, **kwargs)  
        except Exception as e:  
            print(f"An error occurred: {e}")  
    else:  
        try:  
            func(*args, **kwargs)  
        except Exception as e:  
            print(f"An error occurred: {e}")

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
    with zipfile.ZipFile(zip_filename, 'w', zipfile.ZIP_DEFLATED, strict_timestamps=False) as zipf:
        for root, _, files in os.walk(directory):
            for file in files:
                if file != os.path.basename(zip_filename):
                    file_path = os.path.join(root, file)
                    encoded_file_name = file.encode('utf-8', 'ignore').decode('utf-8')
                    zipf.write(file_path, encoded_file_name)

def send_email_with_pdf_download_link(
    user_first_name: str,
    user_last_name: str,
    user_email: str,
    download_link: str,
):
    try:
        send_email(
            toList=[user_email],
            subject=Translator.t('messages.pdf_download_subject'),
            mime_type="html",
            files=[],
            content=Translator.t('messages.send_pdf_download_email').format(user_first_name, user_last_name, download_link)
            )
    except Exception as e:
        cloud_logger.log_exception(e)
        raise HTTPException(status_code=500, detail=str(e))