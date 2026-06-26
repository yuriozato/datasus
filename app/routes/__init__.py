def init_app(app):
    from .main import main_bp
    from .ibge import ibge_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(ibge_bp)