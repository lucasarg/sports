from flask import Blueprint, render_template, session
from app.utils import login_requerido
from app.models import Usuario

main = Blueprint('main', __name__)

@main.route('/')
def home():
    return render_template("index.html")

@main.route('/perfil')
@login_requerido
def perfil():
    usuario = Usuario.query.get(session['usuario_id'])
    return render_template('perfil.html', usuario=usuario)
