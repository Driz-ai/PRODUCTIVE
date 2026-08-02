
from server.config import db, bcrypt
from datetime import datetime
from sqlalchemy.ext.hybrid import hybrid_property



class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer , primary_key= True)
    username = db.Column(db.String(50) , nullable= False , unique=True)
    # date = db.Column(db.DateTime , nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    _password_hash = db.Column(db.String , nullable=False)
    # email = db.Column(db.String , nullable= False , unique = True)
    comments = db.relationship("Comment", back_populates="user" , cascade="all, delete-orphan")
    posts = db.relationship("Post", back_populates="user" , cascade="all, delete-orphan" )

    @hybrid_property
    def password_hash(self):
        raise AttributeError ("password hashes may not be viewed")


    @password_hash.setter
    def password_hash(self , password):
        hashed_password = bcrypt.generate_password_hash(password.encode("utf-8"))
        self._password_hash = hashed_password.decode("utf-8")


    def authenticate(self , password):
        return bcrypt.check_password_hash(self._password_hash,password.encode("utf-8"))


class Post(db.Model):
    __tablename__ = "posts"

    id = db.Column(db.Integer , primary_key = True)
    title = db.Column(db.String(120) , nullable=False)
    content = db.Column(db.Text)
    comments = db.relationship("Comment" , back_populates = "post" , cascade="all, delete-orphan")
    user_id = db.Column(db.Integer , db.ForeignKey("users.id"))
    user = db.relationship("User", back_populates="posts")
class Comment(db.Model):
    __tablename__ = "comments"

    id = db.Column(db.Integer , primary_key = True)
    content = db.Column(db.Text)
    user_id = db.Column(db.Integer , db.ForeignKey("users.id"))
    post_id = db.Column(db.Integer , db.ForeignKey("posts.id"))
    user = db.relationship("User", back_populates="comments")
    post = db.relationship("Post", back_populates="comments")

