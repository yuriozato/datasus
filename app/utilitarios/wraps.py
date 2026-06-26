from functools import wraps
from flask import flash, redirect, url_for, current_app
from app.database.connection import get_db

def with_db(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        conn = get_db()
        if conn is None:
            flash("Erro na conexão com o banco de dados.", "danger")
            current_app.logger.error("Falha ao conectar ao banco.")
            return redirect(url_for("main.index", mensagem="Erro ao conectar ao banco de dados."))
        return f(conn, *args, **kwargs)
    return decorated_function