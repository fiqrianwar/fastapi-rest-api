from pydantic import BaseModel

class BlogCreate(BaseModel):
    title_blog: str
    post_blog: str

class BlogResponse(BaseModel):
    id_blog: int
    title_blog: str
    post_blog: str

    class Config:
        from_attributes = True