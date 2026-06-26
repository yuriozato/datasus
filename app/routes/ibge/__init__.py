from flask import Blueprint

ibge_bp = Blueprint('ibge', __name__, url_prefix='/ibge')

from . import pops_relatorios