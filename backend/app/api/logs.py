from flask import Blueprint, request
from flask_jwt_extended import jwt_required
from ..services import log_service
from . import success, error

logs_bp = Blueprint('logs', __name__)


@logs_bp.route('', methods=['GET'])
@jwt_required()
def list_logs():
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 50, type=int)
    agent_id = request.args.get('agent_id')
    level = request.args.get('level')
    pagination = log_service.list_logs(agent_id=agent_id, level=level, page=page, per_page=per_page)
    return success({
        'logs': [log.to_dict() for log in pagination.items],
        'total': pagination.total,
        'page': pagination.page,
        'pages': pagination.pages,
    })


@logs_bp.route('/<log_id>', methods=['GET'])
@jwt_required()
def get_log(log_id):
    log = log_service.get_log(log_id)
    if not log:
        return error('Log not found', 404)
    return success({'log': log.to_dict()})
