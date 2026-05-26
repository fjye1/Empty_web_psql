from flask import Flask
from flask_wtf import CSRFProtect
from flask_migrate import Migrate
from .extensions import db, login_manager
from app.utils.gravatar import gravatar_url
# from app.context_injectors import pass
csrf = CSRFProtect()


def create_app():
    app = Flask(
        __name__,
        static_folder='../static',
        template_folder='../templates'
    )
    app.config.from_object("config.Config")

    # Init extensions
    csrf.init_app(app)
    db.init_app(app)

    app.jinja_env.filters['gravatar'] = gravatar_url

    # Import models here so Alembic sees them
    from . import models

    migrate = Migrate(app, db)
    login_manager.init_app(app)
    # TODO replace this with auth.login
    login_manager.login_view = "home.index"
    login_manager.login_message_category = "info"

    # Register blueprints
    from app.routes.home import home_bp
    from app.routes.auth import auth_bp


    app.register_blueprint(home_bp)
    app.register_blueprint(auth_bp)


    # app.context_processor(inject_status_colours)

    return app
