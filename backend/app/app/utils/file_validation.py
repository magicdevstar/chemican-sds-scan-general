from fastapi import UploadFile, HTTPException
from typing import List, Optional, Union

# MIME タイプの制限
ALLOWED_MIME_TYPES = {
    "application/pdf",
    "application/vnd.ms-excel",
    "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    "application/msword",
    "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    "application/vnd.ms-powerpoint",
    "application/vnd.openxmlformats-officedocument.presentationml.presentation",
    "text/plain",
    "text/csv",
    "application/rtf",
    "image/jpeg",
    "image/png",
    "image/gif",
}

MAX_FILE_SIZE_MB = 10  # 1ファイルあたりの最大サイズ（MB）
MAX_FILE_COUNT = 5  # 最大ファイル数

async def validate_files(files: Optional[Union[UploadFile, List[UploadFile]]]) -> None:
    """
    ファイルのバリデーションを行う。
    - MIME タイプの制限
    - ファイルサイズ制限（1ファイルあたり）
    - 最大ファイル数の制限
    """
    if not files:
        return

    if not isinstance(files, list):
        files = [files]  # 単一ファイルをリストに変換

    # ファイル数のバリデーション
    if len(files) > MAX_FILE_COUNT:
        raise HTTPException(
            status_code=400,
            detail=f"ファイル数が上限を超えています（最大 {MAX_FILE_COUNT} 件まで）。",
        )

    for file in files:
        # MIME タイプのバリデーション
        if file.content_type not in ALLOWED_MIME_TYPES:
            raise HTTPException(
                status_code=400,
                detail=f"サポートされていないファイル形式です: {file.filename}（MIME タイプ: {file.content_type}）。",
            )

        # ファイルサイズのバリデーション
        try:
            file.file.seek(0)  # ファイルポインタを先頭に戻す
            content = await file.read()  # 非同期でファイル全体を読み取る
            file_size_mb = len(content) / (1024 * 1024)  # バイトをMBに変換

            if file_size_mb > MAX_FILE_SIZE_MB:
                raise HTTPException(
                    status_code=400,
                    detail=f"ファイルサイズが上限を超えています（{file.filename}: {file_size_mb:.2f} MB, 上限: {MAX_FILE_SIZE_MB} MB）。",
                )
        finally:
            # ファイルポインタを先頭に戻す（再利用のため）
            file.file.seek(0)