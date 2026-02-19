from flask import Flask, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from config import Config

# initialize extensions
db = SQLAlchemy()
migrate = Migrate()


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)
    migrate.init_app(app, db)

    # register blueprints
    from routes.auth import auth_bp
    app.register_blueprint(auth_bp)

    @app.route('/ping')
    def ping():
        return jsonify({'message': 'pong'})

    return app


app = create_app()
