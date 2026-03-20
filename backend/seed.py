"""
Run once to populate the DB with demo data:
  flask shell < seed.py
  OR
  python seed.py
"""
import os
from dotenv import load_dotenv

load_dotenv()

from app import create_app
from app.extensions import db
from app.services.auth_service import register_user
from app.services.agent_service import create_agent
from app.services.log_service import create_log
from app.services.key_service import create_key

app = create_app(os.environ.get('FLASK_ENV', 'development'))

with app.app_context():
    # Admin user
    user, _ = register_user('demo@deloitte.com', 'demo1234', role='admin')
    if not user:
        from app.services.auth_service import get_user_by_email
        user = get_user_by_email('demo@deloitte.com')

    # Agents
    agents = [
        create_agent('GPT-4 Summarizer', 'llm', user.id, {'model': 'gpt-4', 'temperature': 0.3}),
        create_agent('Embedding Pipeline', 'embedding', user.id, {'model': 'text-embedding-3-large', 'dims': 1536}),
        create_agent('Intent Classifier', 'classifier', user.id, {'threshold': 0.85}),
        create_agent('RAG Retriever', 'retriever', user.id, {'top_k': 5, 'index': 'prod-v2'}),
        create_agent('Reranker', 'reranker', user.id, {'model': 'cross-encoder/ms-marco-MiniLM-L-6-v2'}),
    ]

    # Set some statuses
    from app.services.agent_service import update_agent
    update_agent(agents[0].id, status='active')
    update_agent(agents[1].id, status='active')
    update_agent(agents[2].id, status='idle')
    update_agent(agents[3].id, status='active')
    update_agent(agents[4].id, status='error')

    # Logs
    import random
    messages = [
        ('info',    'Request processed successfully',         agents[0]),
        ('info',    'Embedding generated in 142ms',          agents[1]),
        ('warning', 'Confidence below threshold (0.72)',      agents[2]),
        ('info',    'Retrieved 5 documents from index',      agents[3]),
        ('error',   'Model timeout after 30s',               agents[4]),
        ('info',    'Summarization complete — 320 tokens',   agents[0]),
        ('info',    'Batch embedding: 128 docs processed',   agents[1]),
        ('error',   'Connection refused to vector store',    agents[3]),
        ('warning', 'Rate limit approaching (80%)',          agents[0]),
        ('info',    'Reranker skipped — single candidate',   agents[4]),
        ('info',    'Cache hit — returning stored response', agents[0]),
        ('error',   'Invalid JSON payload from upstream',    agents[2]),
    ]

    for level, message, agent in messages:
        create_log(
            message=message,
            level=level,
            agent_id=agent.id,
            payload={'latency_ms': random.randint(50, 2000)} if level == 'info' else {'error_code': 500},
        )

    # API Key
    key, raw = create_key('Production Key', user.id)

    print('\n✅ Seed complete!')
    print(f'   Login:  demo@deloitte.com / demo1234')
    print(f'   API key (save it): {raw}')
