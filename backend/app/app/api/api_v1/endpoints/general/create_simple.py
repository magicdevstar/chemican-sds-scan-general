import os
import re
import shutil
import tempfile
import zipfile
from typing import Any

import openpyxl
from app import crud
from app.api import deps
from app.core.config import settings
from app.models.user import User
from app.plugin.cloud_logger import CloudLogger
from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import FileResponse, JSONResponse
from sqlalchemy.orm import Session

router = APIRouter()
cloud_logger = CloudLogger()


def zip_files(directory, zip_filename):
    with zipfile.ZipFile(zip_filename, 'w', zipfile.ZIP_DEFLATED, strict_timestamps=False) as zipf:
        for root, _, files in os.walk(directory):
            for file in files:
                if file != os.path.basename(zip_filename):
                    file_path = os.path.join(root, file)
                    encoded_file_name = file.encode('utf-8', 'ignore').decode('utf-8')
                    zipf.write(file_path, encoded_file_name)

def show_inequality_min(concentration_inequality_sign):
    if concentration_inequality_sign in [1, 2, 3, 6, 7, 8, 9]:
        return True
    elif concentration_inequality_sign in [4, 5]:
        return False
    else:
        return False

def show_inequality_max(concentration_inequality_sign):
    if concentration_inequality_sign in [4, 5, 6, 7, 8, 9]:
        return True
    elif concentration_inequality_sign in [1, 2, 3]:
        return False
    else:
        return False

def inequality_min(concentration_inequality_sign):
    if concentration_inequality_sign == 1:
        return 'と等しい'
    elif concentration_inequality_sign in [2, 6, 7]:
        return '以上'
    elif concentration_inequality_sign in [3, 8, 9]:
        return 'より大きい'
    else:
        return ''

def inequality_max(concentration_inequality_sign):
    if concentration_inequality_sign in [4, 6, 8]:
        return '以下'
    elif concentration_inequality_sign in [5, 7, 9]:
        return '未満'
    else:
        return ''

def calc_concentration_middle(concentration_min, concentration_max, concentration_inequality_sign):
    if concentration_inequality_sign == 0:
        return 0
    if concentration_inequality_sign in [1, 2, 3]:
        return concentration_min
    if concentration_inequality_sign in [4, 5]:
        return concentration_max
    if concentration_inequality_sign in [6, 7, 8, 9]:
        return concentration_max


def create_work_step_txt_v2(temp_dir, sds, cas_count, cannot_create_count):
    content = (
        "対象SDSのうちCAS番号が記載されているもののみを出力します。\n\n"
        f"対象SDS {settings.ORIGIN_URL}/#/dashboard/sds/index?uuid={sds.uuid}&name={sds.name}\n"
        f"対象件数 {cas_count}件\n\n"
        f"■ 操作方法\n"
        f"1. 「マクロを有効にする」をクリック\n"
        f"2. 「OK」をクリック\n"
        f"3. 「リスクアセスメントシート」でM12セル「CAS番号から入力」をクリック\n"
    )

    txt_file_path = os.path.join(temp_dir, "readme.txt")
    with open(txt_file_path, 'w', encoding='utf-8') as txt_file:
        txt_file.write(content)
    
    return txt_file_path


def create_work_step_txt_v3(temp_dir, sds, product_count):
    content = (
        "対象SDSのうちCAS番号が記載されているもののみを出力します。\n\n"
        f"対象SDS {settings.ORIGIN_URL}/#/dashboard/sds/index?uuid={sds.uuid}&name={sds.name}\n"
        f"対象件数 {product_count}件\n\n"
        f"■ 操作方法\n"
        f"1. 「マクロを有効にする」をクリック\n"
        f"2. 「OK」をクリック\n"
        f"3. 「リスクアセスメントシート」でB23セル「CAS RNで検索」をクリック\n"
    )
    
    txt_file_path = os.path.join(temp_dir, "readme.txt")
    with open(txt_file_path, 'w', encoding='utf-8') as txt_file:
        txt_file.write(content)
    
    return txt_file_path


@router.get("/{sds_id}")
def get_create_simple_files(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    current_user: User = Depends(deps.get_current_active_user),
    client_ip=Depends(deps.is_whitelist_ip),
) -> Any:
    try:
        temp_dir = tempfile.mkdtemp(dir="/tmp")
        os.makedirs(temp_dir, exist_ok=True)
        
        sds = crud.sds.get_sds(db=db, uuid=sds_id, has_product=True, has_section3=True)

        if sds is None:
            return JSONResponse(status_code=400, content="Bad Request",)
        # 自分以外の企業のデータを閲覧しようとしたらエラーを出す
        if current_user.company_id != sds.company_id:
            return JSONResponse(status_code=403, content="Not Authenticated",)

        cas_count = 0
        cannot_create_count = 0
        CAS_REGEX = r"^\d{1,7}-\d{2}-\d$"

        for product in sds.sds_products:
            for section3 in product.sds_section3.material_list:
                
                # CAS番号が一つもない場合はスキップ
                if all(not re.search(CAS_REGEX, cas.cas_number) for cas in section3.cas_list):
                    cannot_create_count += 1
                    continue

                for cas in section3.cas_list:

                    # CAS番号の形式をチェック -> エクセル出力
                    if re.match(CAS_REGEX, cas.cas_number):
                        output_file_name = f"{cas.cas_number}.xlsm"
                        output_file_path = os.path.join(temp_dir, output_file_name)

                        shutil.copy("app/files/CREATE-SIMPLE_v2.xlsm", output_file_path)

                        workbook = openpyxl.load_workbook(output_file_path, keep_vba=True)
                        sheet = workbook["リスクアセスメントシート"]
                        sheet["D10"] = product.name
                        sheet["D12"] = cas.cas_number
                        workbook.save(output_file_path)

                        cas_count += 1


        create_work_step_txt_v2(temp_dir, sds, cas_count, cannot_create_count)

        zip_filename = f"CREATE SIMPLE.zip"
        zip_path = os.path.join(temp_dir, zip_filename)
        zip_files(temp_dir, zip_path)

        return FileResponse(zip_path, headers={"Content-Disposition": f"attachment; filename={zip_filename}"})

    except Exception as e:
        cloud_logger.log_exception(e)
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/v3/{sds_id}")
def get_create_simple_files_v3(
    *,
    db: Session = Depends(deps.get_db),
    sds_id: str = "",
    current_user: User = Depends(deps.get_current_active_user),
    client_ip=Depends(deps.is_whitelist_ip),
) -> Any:
    try:
        temp_dir = tempfile.mkdtemp(dir="/tmp")
        os.makedirs(temp_dir, exist_ok=True)
        
        sds = crud.sds.get_sds(db=db, uuid=sds_id, has_product=True, has_section3=True)

        if sds is None:
            return JSONResponse(status_code=400, content="Bad Request",)
        # 自分以外の企業のデータを閲覧しようとしたらエラーを出す
        if current_user.company_id != sds.company_id:
            return JSONResponse(status_code=403, content="Not Authenticated",)

        can_create_count = 0
        cannot_create_count = 0
        CAS_REGEX = r"^\d{1,7}-\d{2}-\d$"

        for idx, product in enumerate(sds.sds_products):
            material_list = product.sds_section3.material_list
            # 正規表現でCAS番号をチェック
            cas_list = [{
                "cas_number": cas.cas_number,
                "concentration": calc_concentration_middle(section3.concentration_min, section3.concentration_max, section3.concentration_inequality_sign),
                "concentration_min": section3.concentration_min if section3.concentration_min else 0,
                "concentration_max": section3.concentration_max if section3.concentration_max else 0,
                "concentration_inequality_sign": section3.concentration_inequality_sign if section3.concentration_inequality_sign else 0,
            } for section3 in material_list for cas in section3.cas_list if re.match(CAS_REGEX, cas.cas_number)]

            if len(cas_list) == 0:
                cannot_create_count += 1
                continue

            can_create_count += 1

            # concentrationを降順にソートし、10個で切り取る（CREATE-SIMPLE v3.0の上限）
            cas_list = sorted(cas_list, key=lambda x: x["concentration"], reverse=True)[:10]

            output_file_name = f"CREATE-SIMPLE_v3.0_{idx + 1}.xlsm"
            output_file_path = os.path.join(temp_dir, output_file_name)

            shutil.copy(f"app/files/CREATE-SIMPLE_v3.0_{len(cas_list)}.xlsm", output_file_path)

            workbook = openpyxl.load_workbook(output_file_path, keep_vba=True)
            sheet = workbook["リスクアセスメントシート"]
            sheet["D14"] = product.name
            sheet["D15"] = product.name

            cas_start_row = 25
            for i, cas in enumerate(cas_list):
                sheet[f"C{cas_start_row + i * 6}"] = cas["cas_number"]
                #concentration_text = f"{cas['concentration_min'] if show_inequality_min(cas['concentration_inequality_sign']) else ''}{inequality_min(cas['concentration_inequality_sign'])}{cas['concentration_max'] if show_inequality_max(cas['concentration_inequality_sign']) else ''}{inequality_max(cas['concentration_inequality_sign'])}"
                concentration = cas['concentration']
                if concentration != 0:
                    sheet[f"J{cas_start_row + i * 6}"] = concentration

            workbook.save(output_file_path)

        create_work_step_txt_v3(temp_dir, sds, can_create_count)

        zip_filename = f"CREATE SIMPLE.zip"
        zip_path = os.path.join(temp_dir, zip_filename)
        zip_files(temp_dir, zip_path)

        return FileResponse(zip_path, headers={"Content-Disposition": f"attachment; filename={zip_filename}"})

    except Exception as e:
        cloud_logger.log_exception(e)
        raise HTTPException(status_code=500, detail=str(e))