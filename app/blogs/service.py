from .repository import BlogRepository

class BlogService:
    def __init__(self):
        self.repo = BlogRepository()

    def create_blog(self, db, data):
        return self.repo.create(db, data)

    def get_blogs(self, db):
        return self.repo.get_all(db)

    def get_blog(self, db, blog_id):
        blog = self.repo.get_by_id(db, blog_id)
        if not blog:
            raise Exception("Blog not found")
        return blog

    def delete_blog(self, db, blog_id):
        return self.repo.delete(db, blog_id)