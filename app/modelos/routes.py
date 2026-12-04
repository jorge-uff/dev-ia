from flask import render_template

from . import bp


# O endpoint 'index' deve continuar existindo: o navbar aponta para ele.
@bp.route("/")
def index():
    return render_template("em_construcao.html", titulo="Comparativo de Modelos")
