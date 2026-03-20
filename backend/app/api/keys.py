from flask import Blueprint, request
from flask_jwt_extended import jwt_required, get_jwt_identity
from ..services import key_service
from . import success, error

keys_bp = Blueprint('keys', __name__)


@keys_bp.route('', methods=['GET'])
@jwt_required()
def list_keys():
    user_id = get_jwt_identity()
    keys = key_service.list_keys(owner_id=user_id)
    return success({'keys': [k.to_dict() for k in keys]})


@keys_bp.route('', methods=['POST'])
@jwt_required()
def create_key():
    user_id = get_jwt_identity()
    data = request.get_json() or {}
    name = data.get('name', '').strip()
    if not name:
        return error('name is required')

    key, raw_key = key_service.create_key(name=name, owner_id=user_id)
    result = key.to_dict()
    result['key'] = raw_key  # plaintext returned only on creation
    return success({'key': result}, 201)


@keys_bp.route('/<key_id>', methods=['DELETE'])
@jwt_required()
def delete_key(key_id):
    user_id = get_jwt_identity()
    deleted = key_service.delete_key(key_id=key_id, owner_id=user_id)
    if not deleted:
        return error('Key not found', 404)
    return success({'message': 'Key revoked'})
