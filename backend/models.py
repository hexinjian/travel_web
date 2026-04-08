from flask_sqlalchemy import SQLAlchemy
from flask import request

db = SQLAlchemy()

class User(db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    password_hash = db.Column(db.String(200), nullable=False)
    avatar = db.Column(db.String(200))
    nickname = db.Column(db.String(50))
    gender = db.Column(db.String(10))
    birthday = db.Column(db.Date)
    phone = db.Column(db.String(20))
    location = db.Column(db.String(100))
    bio = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=db.func.current_timestamp())
    updated_at = db.Column(db.DateTime, default=db.func.current_timestamp(), onupdate=db.func.current_timestamp())
    
    diaries = db.relationship('Diary', backref='author', lazy=True)
    
    def to_dict(self):
        avatar_url = self.avatar
        if avatar_url and not avatar_url.startswith(('http://', 'https://')):
            base_url = request.url_root.rstrip('/')
            avatar_url = f'{base_url}/uploads/{avatar_url}'
        
        return {
            'id': self.id,
            'username': self.username,
            'email': self.email,
            'avatar': avatar_url,
            'nickname': self.nickname,
            'gender': self.gender,
            'birthday': str(self.birthday) if self.birthday else None,
            'phone': self.phone,
            'location': self.location,
            'bio': self.bio,
            'created_at': str(self.created_at)
        }

class Place(db.Model):
    __tablename__ = 'places'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    address = db.Column(db.String(200))
    phone = db.Column(db.String(20))
    website = db.Column(db.String(200))
    opening_hours = db.Column(db.String(100))
    price = db.Column(db.String(50))
    rating = db.Column(db.Float, default=0.0)
    image = db.Column(db.String(200))
    latitude = db.Column(db.Float)
    longitude = db.Column(db.Float)
    category = db.Column(db.String(50))
    created_at = db.Column(db.DateTime, default=db.func.current_timestamp())
    updated_at = db.Column(db.DateTime, default=db.func.current_timestamp(), onupdate=db.func.current_timestamp())
    
    diaries = db.relationship('Diary', backref='place', lazy=True)
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'address': self.address,
            'phone': self.phone,
            'website': self.website,
            'opening_hours': self.opening_hours,
            'price': self.price,
            'rating': self.rating,
            'image': self.image,
            'latitude': self.latitude,
            'longitude': self.longitude,
            'category': self.category,
            'created_at': str(self.created_at)
        }

class Diary(db.Model):
    __tablename__ = 'diaries'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    content = db.Column(db.Text, nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    place_id = db.Column(db.Integer, db.ForeignKey('places.id'))
    images = db.Column(db.String(500))
    video = db.Column(db.String(200))
    publish_status = db.Column(db.String(20), default='draft')
    created_at = db.Column(db.DateTime, default=db.func.current_timestamp())
    updated_at = db.Column(db.DateTime, default=db.func.current_timestamp(), onupdate=db.func.current_timestamp())
    
    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'content': self.content,
            'user_id': self.user_id,
            'place_id': self.place_id,
            'images': self.images,
            'video': self.video,
            'publish_status': self.publish_status,
            'created_at': str(self.created_at),
            'author': self.author.to_dict() if self.author else None
        }
