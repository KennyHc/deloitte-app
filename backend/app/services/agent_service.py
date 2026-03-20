from ..models.agent import Agent
from ..extensions import db


def list_agents(owner_id=None, status=None, page=1, per_page=20):
    query = Agent.query
    if owner_id:
        query = query.filter_by(owner_id=owner_id)
    if status:
        query = query.filter_by(status=status)
    return query.order_by(Agent.created_at.desc()).paginate(
        page=page, per_page=per_page, error_out=False
    )


def get_agent(agent_id: str):
    return db.session.get(Agent, agent_id)


def create_agent(name: str, type: str, owner_id: str, config: dict = None):
    agent = Agent(name=name, type=type, owner_id=owner_id, config=config or {})
    db.session.add(agent)
    db.session.commit()
    return agent


def update_agent(agent_id: str, **kwargs):
    agent = get_agent(agent_id)
    if not agent:
        return None
    allowed = {'name', 'status', 'config'}
    for key, value in kwargs.items():
        if key in allowed:
            setattr(agent, key, value)
    db.session.commit()
    return agent


def delete_agent(agent_id: str):
    agent = get_agent(agent_id)
    if not agent:
        return False
    db.session.delete(agent)
    db.session.commit()
    return True
