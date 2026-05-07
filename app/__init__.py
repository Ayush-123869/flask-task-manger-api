from flask import Flask
from app.config import Config
from app.extensions import db

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Initialize Flask extensions here
    db.init_app(app)
    from app.extensions import migrate, bcrypt, jwt
    migrate.init_app(app, db)
    bcrypt.init_app(app)
    jwt.init_app(app)

    # Register blueprints here
    from app.routes.main import main as main_bp
    app.register_blueprint(main_bp)

    from app.routes.auth import auth as auth_bp
    app.register_blueprint(auth_bp, url_prefix='/api/auth')

    from app.routes.tasks import tasks as tasks_bp
    app.register_blueprint(tasks_bp, url_prefix='/api/tasks')
    
    from app.utils.errors import errors_bp
    app.register_blueprint(errors_bp)

    return app
