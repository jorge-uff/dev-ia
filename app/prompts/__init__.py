# Blueprint 'prompts' - responsável: Theodoro
from flask import Blueprint

bp = Blueprint("prompts", __name__)

from . import models, routes  # noqa: E402,F401
