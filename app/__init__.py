from flask import Flask
from app.database.connection import close_db
from app.routes import init_app as init_routes
from app.config import DevelopmentConfig

def create_app(config_class=DevelopmentConfig):
    app = Flask(__name__)
    app.config.from_object(config_class)

    init_routes(app)

    @app.teardown_appcontext
    def teardown_db(exception=None):
        close_db(exception)

    return app