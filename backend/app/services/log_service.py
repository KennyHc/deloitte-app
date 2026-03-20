from ..models.log import Log
from ..models.agent import Agent
from ..extensions import db


def list_logs(agent_id=None, level=None, page=1, per_page=50):
    query = Log.query
    if agent_id:
        query = query.filter_by(agent_id=agent_id)
    if level:
        query = query.filter_by(level=level)
    return query.order_by(Log.created_at.desc()).paginate(
        page=page, per_page=per_page, error_out=False
    )


def get_log(log_id: str):
    return db.session.get(Log, log_id)


def create_log(message: str, level: str = 'info', agent_id: str = None, payload: dict = None):
    log = Log(message=message, level=level, agent_id=agent_id, payload=payload or {})
    db.session.add(log)
    db.session.commit()
    return log


def get_stats():
    total_agents = Agent.query.count()
    active_agents = Agent.query.filter_by(status='active').count()
    total_logs = Log.query.count()
    error_logs = Log.query.filter_by(level='error').count()
    return {
        'total_agents': total_agents,
        'active_agents': active_agents,
        'total_logs': total_logs,
        'error_logs': error_logs,
        'error_rate': round(error_logs / total_logs * 100, 2) if total_logs > 0 else 0,
    }
