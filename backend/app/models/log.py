import uuid
from datetime import datetime
from ..extensions import db


class Log(db.Model):
    __tablename__ = 'logs'

    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    agent_id = db.Column(db.String(36), db.ForeignKey('agents.id'), nullable=True)
    level = db.Column(db.String(20), nullable=False, default='info')  # info | warning | error
    message = db.Column(db.Text, nullable=False)
    payload = db.Column(db.JSON, default=dict)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'agent_id': self.agent_id,
            'level': self.level,
            'message': self.message,
            'payload': self.payload,
            'created_at': self.created_at.isoformat(),
        }
