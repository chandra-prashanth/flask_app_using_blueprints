from blueprintapp.app import db
from datetime import datetime

class Member(db.Model):
    __tablename__ = 'members'

    member_id = db.Column(db.Integer,primary_key=True)
    name = db.Column(db.String(255),nullable=False)
    email = db.Column(db.String(255),nullable=False)
    timestamp = db.Column(db.DateTime,nullable=False,default=datetime.utcnow)

    def __repr__(self):
        return f"<Member data: {self.name} ,{self.email}>"
    
    def get_id(self):
        return self.member_id