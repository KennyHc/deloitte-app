import secrets
import bcrypt
from ..models.api_key import ApiKey
from ..extensions import db


def _hash_key(raw_key: str) -> str:
    return bcrypt.hashpw(raw_key.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')


def list_keys(owner_id: str):
    return ApiKey.query.filter_by(owner_id=owner_id).order_by(ApiKey.created_at.desc()).all()


def create_key(name: str, owner_id: str):
    raw_key = secrets.token_urlsafe(32)
    key = ApiKey(name=name, key_hash=_hash_key(raw_key), owner_id=owner_id)
    db.session.add(key)
    db.session.commit()
    return key, raw_key  # raw_key returned only once


def delete_key(key_id: str, owner_id: str):
    key = ApiKey.query.filter_by(id=key_id, owner_id=owner_id).first()
    if not key:
        return False
    db.session.delete(key)
    db.session.commit()
    return True
