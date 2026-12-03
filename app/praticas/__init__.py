# Blueprint 'praticas' - responsável: Luis
from flask import Blueprint

bp = Blueprint("praticas", __name__)

from . import models, routes  # noqa: E402,F401
