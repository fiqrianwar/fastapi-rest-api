from sqlalchemy import Column, Integer, String, Text
from ..db import Base

class Blogs(Base):
    __tablename__ = "blogs"

    id_blog = Column(Integer, primary_key=True, index=True)
    title_blog = Column(String)
    post_blog = Column(Text)