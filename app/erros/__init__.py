# Blueprint 'erros' (páginas 404/500) - responsável: Murilo
from flask import Blueprint

bp = Blueprint("erros", __name__)

from . import routes  # noqa: E402,F401
