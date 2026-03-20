from flask import Blueprint, request
from flask_jwt_extended import jwt_required, get_jwt_identity
from ..services import agent_service
from . import success, error

agents_bp = Blueprint('agents', __name__)


@agents_bp.route('', methods=['GET'])
@jwt_required()
def list_agents():
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 20, type=int)
    status = request.args.get('status')
    pagination = agent_service.list_agents(status=status, page=page, per_page=per_page)
    return success({
        'agents': [a.to_dict() for a in pagination.items],
        'total': pagination.total,
        'page': pagination.page,
        'pages': pagination.pages,
    })


@agents_bp.route('/<agent_id>', methods=['GET'])
@jwt_required()
def get_agent(agent_id):
    agent = agent_service.get_agent(agent_id)
    if not agent:
        return error('Agent not found', 404)
    return success({'agent': agent.to_dict()})


@agents_bp.route('', methods=['POST'])
@jwt_required()
def create_agent():
    user_id = get_jwt_identity()
    data = request.get_json() or {}
    name = data.get('name', '').strip()
    agent_type = data.get('type', '').strip()
    config = data.get('config', {})

    if not name or not agent_type:
        return error('name and type are required')

    agent = agent_service.create_agent(name=name, type=agent_type, owner_id=user_id, config=config)
    return success({'agent': agent.to_dict()}, 201)


@agents_bp.route('/<agent_id>', methods=['PATCH'])
@jwt_required()
def update_agent(agent_id):
    data = request.get_json() or {}
    allowed = {'name', 'status', 'config'}
    updates = {k: v for k, v in data.items() if k in allowed}

    agent = agent_service.update_agent(agent_id, **updates)
    if not agent:
        return error('Agent not found', 404)
    return success({'agent': agent.to_dict()})


@agents_bp.route('/<agent_id>', methods=['DELETE'])
@jwt_required()
def delete_agent(agent_id):
    deleted = agent_service.delete_agent(agent_id)
    if not deleted:
        return error('Agent not found', 404)
    return success({'message': 'Agent deleted'})
