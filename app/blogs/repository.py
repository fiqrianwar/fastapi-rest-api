from . import models
from sqlalchemy.orm import Session
from . import schemas

class BlogRepository:
    def create(self, db: Session, data: schemas.BlogCreate):
        blogs = models.Blogs(**data.model_dump())
        db.add(blogs)
        db.commit()
        db.refresh(blogs)
        return blogs

    def get_all(self, db: Session):
        return db.query(models.Blogs).all()

    def get_by_id(self, db: Session, blog_id: int):
        return db.query(models.Blogs).filter(models.Blogs.id_blog == blog_id).first()

    def delete(self, db: Session, blog_id: int):
        blog = self.get_by_id(db, blog_id)
        if blog:
            db.delete(blog)
            db.commit()
        return blog