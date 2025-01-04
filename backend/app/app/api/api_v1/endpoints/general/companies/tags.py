from typing import Any, List

from app import crud, schemas
from app.api import deps
from app.plugin.cloud_logger import CloudLogger

from fastapi import APIRouter, Depends, Body, HTTPException, Path, status
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse, Response
from sqlalchemy.orm import Session

router = APIRouter()
cloud_logger = CloudLogger()

@router.get("", response_model=List[schemas.tag.TagResponse],)
def get_company_tags(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    company=Depends(deps.is_company_user),
    client_ip=Depends(deps.is_whitelist_ip),
) -> Any:
    try:
        tags = crud.tag.get_company_tags(db = db, company_id=company_id)
        tags.sort(key=lambda tag: tag.id)
        res = jsonable_encoder(tags)
        return JSONResponse(content = res)

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)


@router.post("", response_model=schemas.tag.TagResponse)
def create_company_tag(
    *,
    db: Session = Depends(deps.get_db),
    company_id: str = "",
    update_data: schemas.tag.TagUpdateRequest,
    company=Depends(deps.is_company_user),
    client_ip=Depends(deps.is_whitelist_ip),
    has_permission=Depends(deps.has_tag_create_permission),
) -> Any:
    name = update_data.name
    color = update_data.color

    # Validate input length
    if len(name) > 45:
        raise HTTPException(status_code=400, detail="Tag name is too long. Maximum length is 45 characters.")

    try:
        # Check if tag with the same name and company_id already exists and is not deleted
        existing_tag = crud.tag.get_all_by_name_company_id_not_delete(db, name=name, company_id=company_id)
        if existing_tag:
            return JSONResponse(
                status_code=400,
                content={"detail": "The tag with this tag name already exists in the system."}
            )

        # If tag exists but is deleted, restore it
        tag = crud.tag.get_by_name(db, name=name, company_id=company_id)
        if tag:
            tag.deleted_at = None
            tag.color = color
            db.commit()
            tag_response = schemas.tag.TagResponse(
                company_id=tag.company_id,
                name=tag.name,
                id=tag.id,
                created_at=tag.created_at,
                updated_at=tag.updated_at,
            )
            return tag_response

        # Create a new tag if it does not exist
        tag_in = schemas.tag.TagCreate(
            company_id=company_id,
            name=name,
            color=color
        )
        tag = crud.tag.create(db, obj_in=tag_in)
        db.commit()

        tag_response = schemas.tag.TagResponse(
            company_id=tag.company_id,
            name=tag.name,
            color=tag.color,
            id=tag.id,
            created_at=tag.created_at,
            updated_at=tag.updated_at,
        )

        return tag_response

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        raise HTTPException(status_code=500, detail="Internal Server Error")


@router.put("/{id}", response_model=schemas.tag.TagResponse)
def update_tag(
    *,
    db: Session = Depends(deps.get_db),
    id: int = Path(...),
    company_id: str = Path(...),
    company=Depends(deps.is_company_user),
    client_ip=Depends(deps.is_whitelist_ip),
    update_data: schemas.tag.TagUpdateRequest,
    has_permission=Depends(deps.has_tag_edit_permission),
) -> Any:
    # Validate input length
    if len(update_data.name) > 45:
        raise HTTPException(status_code=400, detail="Tag name is too long. Maximum length is 45 characters.")

    try:
        # Check if tag with the same name and company_id already exists and is not deleted
        existing_tag = crud.tag.get_all_by_name_company_id_not_delete(db, name=update_data.name, company_id=company_id)
        for tag in existing_tag:
            # 自身以外の同じ名前のタグが存在する場合はエラー
            if tag.id != id:
                return JSONResponse(
                    status_code=400,
                    content={"detail": "The tag with this tag name already exists in the system."}
                )


        name = update_data.name
        color = update_data.color
        tag = crud.tag.get_by_id(db, id=id, company_id=company_id)
        if tag is None:
            return JSONResponse(status_code=400, content="Bad Request",)

        tag = crud.tag.update(db, id=id, name=name, color=color)

        db.commit()

        return JSONResponse(status_code=200, content="succesful")

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)


@router.delete("/{id}", response_model=schemas.tag.TagResponse)
def delete_tag(
    *,
    db: Session = Depends(deps.get_db),
    id: int = Path(...),
    company_id: str = Path(...),
    company=Depends(deps.is_company_user),
    client_ip=Depends(deps.is_whitelist_ip),
    has_permission=Depends(deps.has_tag_delete_permission),
) -> Any:
    try:
        tag = crud.tag.get_by_id(db, id=id, company_id=company_id)
        if tag is None:
            return JSONResponse(status_code=400, content="This tag doesn't exist in the database.",)

        tag = crud.tag.delete(db, id=id)
        crud.sdsTag.delete_tags_id(db, tag_id=id)
        db.commit()

        return JSONResponse(status_code=200, content="succesful")

    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)
