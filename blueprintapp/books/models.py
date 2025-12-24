from blueprintapp.app import db
from datetime import datetime

class Books(db.Model):
    __tablename__ = 'books'

    book_id = db.Column(db.Integer,primary_key=True)
    title = db.Column(db.String(255),nullable=False)
    author = db.Column(db.String(255),nullable=False)
    timestamp = db.Column(db.DateTime,nullable=False,default=datetime.utcnow)

    def __repr__(self):
        return f"<Books data book name:{self.title} ,author:{self.author}>"
    
    def get_id(self):
        return self.book_id
    


    