import bcrypt
from ..models.user import User
from ..extensions import db


def hash_password(password: str) -> str:
    return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')


def check_password(password: str, password_hash: str) -> bool:
    return bcrypt.checkpw(password.encode('utf-8'), password_hash.encode('utf-8'))


def get_user_by_email(email: str):
    return User.query.filter_by(email=email).first()


def get_user_by_id(user_id: str):
    return db.session.get(User, user_id)


def register_user(email: str, password: str, role: str = 'viewer'):
    if get_user_by_email(email):
        return None, 'Email already registered'

    user = User(
        email=email,
        password_hash=hash_password(password),
        role=role,
    )
    db.session.add(user)
    db.session.commit()
    return user, None


def authenticate_user(email: str, password: str):
    user = get_user_by_email(email)
    if not user or not check_password(password, user.password_hash):
        return None, 'Invalid email or password'
    return user, None
