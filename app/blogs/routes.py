from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..db import SessionLocal
from . import schemas
from .service import BlogService

router = APIRouter()
service = BlogService()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/blogs", response_model=schemas.BlogResponse)
def create_blog(data: schemas.BlogCreate, db: Session = Depends(get_db)):
    return service.create_blog(db, data)

@router.get("/blogs", response_model=list[schemas.BlogResponse])
def get_blogs(db: Session = Depends(get_db)):
    return service.get_blogs(db)

@router.get("/blogs/{blog_id}", response_model=schemas.BlogResponse)
def get_blog(blog_id: int, db: Session = Depends(get_db)):
    try:
        return service.get_blog(db, blog_id)
    except:
        raise HTTPException(status_code=404, detail="Blog not found")

@router.delete("/blogs/{blog_id}")
def delete_blog(blog_id: int, db: Session = Depends(get_db)):
    return service.delete_blog(db, blog_id)