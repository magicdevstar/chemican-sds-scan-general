from fastapi import APIRouter, HTTPException, Depends, Body
from sqlalchemy.orm import Session
from typing import List
from app import crud, models, schemas
from app.api import deps

router = APIRouter()

@router.post("/tags/", response_model=schemas.Tag)
def create_tag(
    *,
    db: Session = Depends(deps.get_db),
    tag_in: schemas.TagCreate
):
    """
    Create a new tag.
    """
    tag = crud.tag.create(db=db, obj_in=tag_in)
    return tag

@router.get("/tags/", response_model=List[schemas.Tag])
def read_tags(
    db: Session = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100
):
    """
    Retrieve tags.
    """
    tags = crud.tag.get_multi(db=db, skip=skip, limit=limit)
    return tags

@router.put("/tags/{tag_id}", response_model=schemas.Tag)
def update_tag(
    *,
    db: Session = Depends(deps.get_db),
    tag_id: int,
    tag_in: schemas.TagUpdate
):
    """
    Update a tag.
    """
    tag = crud.tag.get(db=db, id=tag_id)
    if not tag:
        raise HTTPException(status_code=404, detail="Tag not found")
    tag = crud.tag.update(db=db, db_obj=tag, obj_in=tag_in)
    return tag

@router.delete("/tags/{tag_id}", response_model=schemas.Tag)
def delete_tag(
    *,
    db: Session = Depends(deps.get_db),
    tag_id: int
):
    """
    Delete a tag.
    """
    tag = crud.tag.get(db=db, id=tag_id)
    if not tag:
        raise HTTPException(status_code=404, detail="Tag not found")
    tag = crud.tag.remove(db=db, id=tag_id)
    return tag
