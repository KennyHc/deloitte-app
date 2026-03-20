from flask import Blueprint
from flask_jwt_extended import jwt_required
from ..services import log_service
from . import success

stats_bp = Blueprint('stats', __name__)


@stats_bp.route('', methods=['GET'])
@jwt_required()
def get_stats():
    stats = log_service.get_stats()
    return success({'stats': stats})
