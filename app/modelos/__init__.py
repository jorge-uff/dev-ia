# Blueprint 'modelos' - responsável: Touchon
from flask import Blueprint

bp = Blueprint("modelos", __name__)

from . import models, routes  # noqa: E402,F401
