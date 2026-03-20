from flask import Flask, jsonify
from .config import config
from .extensions import db, migrate, jwt, cors


def create_app(config_name='default'):
    app = Flask(__name__)
    app.config.from_object(config[config_name])

    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)
    cors.init_app(app, resources={r'/*': {'origins': '*'}})

    from .api.auth import auth_bp
    from .api.agents import agents_bp
    from .api.keys import keys_bp
    from .api.logs import logs_bp
    from .api.stats import stats_bp

    app.register_blueprint(auth_bp, url_prefix='/auth')
    app.register_blueprint(agents_bp, url_prefix='/api/agents')
    app.register_blueprint(keys_bp, url_prefix='/api/keys')
    app.register_blueprint(logs_bp, url_prefix='/api/logs')
    app.register_blueprint(stats_bp, url_prefix='/api/stats')

    # Import models so Alembic can detect them
    from .models import user, agent, api_key, log  # noqa

    _register_error_handlers(app)
    return app


def _register_error_handlers(app):
    @app.errorhandler(400)
    def bad_request(e):
        return jsonify({'data': None, 'error': str(e), 'status': 400}), 400

    @app.errorhandler(401)
    def unauthorized(e):
        return jsonify({'data': None, 'error': 'Unauthorized', 'status': 401}), 401

    @app.errorhandler(403)
    def forbidden(e):
        return jsonify({'data': None, 'error': 'Forbidden', 'status': 403}), 403

    @app.errorhandler(404)
    def not_found(e):
        return jsonify({'data': None, 'error': 'Resource not found', 'status': 404}), 404

    @app.errorhandler(500)
    def internal_error(e):
        return jsonify({'data': None, 'error': 'Internal server error', 'status': 500}), 500
