# Blueprint 'contato' - responsável: Murilo
from flask import Blueprint

bp = Blueprint("contato", __name__)

from . import models, routes  # noqa: E402,F401
