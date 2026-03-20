import uuid
from datetime import datetime
from ..extensions import db


class User(db.Model):
    __tablename__ = 'users'

    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    email = db.Column(db.String(255), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), nullable=False, default='viewer')  # admin | viewer
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    agents = db.relationship('Agent', backref='owner', lazy=True)
    api_keys = db.relationship('ApiKey', backref='owner', lazy=True)

    def to_dict(self):
        return {
            'id': self.id,
            'email': self.email,
            'role': self.role,
            'created_at': self.created_at.isoformat(),
        }
