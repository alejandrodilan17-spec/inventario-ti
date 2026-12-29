import json
import logging
import os
import sqlite3
from datetime import UTC, datetime
from functools import wraps

from flask import (
    Flask,
    abort,
    redirect,
    render_template,
    request,
    session,
    url_for,
)
from flask_wtf.csrf import CSRFProtect
from werkzeug.security import check_password_hash

app = Flask(__name__)

logging.basicConfig(
    level=logging.INFO,
    format="%(message)s"
)

@app.after_request
def registrar_solicitud(response):
    registro = {
        "fecha": datetime.now(UTC).isoformat(),
        "nivel": "INFO",
        "evento": "solicitud_http",
        "metodo": request.method,
        "ruta": request.path,
        "estado_http": response.status_code
    }

    app.logger.info(json.dumps(registro))

    return response

app.config["SECRET_KEY"] = os.environ["SECRET_KEY"]

app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

DB = os.environ.get("DB_PATH", "inventario.db")

csrf = CSRFProtect(app)

@app.after_request
def agregar_cabeceras_seguridad(response):
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"

    response.headers["Content-Security-Policy"] = (
        "default-src 'self'; "
        "script-src 'self'; "
        "style-src 'self' 'unsafe-inline'; "
        "img-src 'self' data:; "
        "object-src 'none'; "
        "base-uri 'self'; "
        "frame-ancestors 'none'; "
        "form-action 'self'"
    )

    return response

def login_required(func):
    @wraps(func)
    def decorated_function(*args, **kwargs):
        if not session.get("usuario"):
            return redirect(url_for("login"))

        return func(*args, **kwargs)

    return decorated_function

def init_db():
    with sqlite3.connect(DB) as conn:
        conn.execute("CREATE TABLE IF NOT EXISTS equipos (id INTEGER PRIMARY KEY AUTOINCREMENT, nombre TEXT NOT NULL, tipo TEXT NOT NULL, estado TEXT NOT NULL)")

def listar_equipos():
    with sqlite3.connect(DB) as conn:
        conn.row_factory = sqlite3.Row
        return conn.execute("SELECT * FROM equipos ORDER BY id DESC").fetchall()


@app.route("/login", methods=["GET", "POST"])
def login():
    error = None

    if request.method == "POST":
        usuario = request.form.get("usuario", "")
        password = request.form.get("password", "")

        usuario_configurado = os.environ["ADMIN_USER"]
        password_hash = os.environ["ADMIN_PASSWORD_HASH"]

        if (
            usuario == usuario_configurado
            and check_password_hash(password_hash, password)
        ):
            session.clear()
            session["usuario"] = usuario

            return redirect(url_for("inicio"))

        error = "Usuario o contraseña incorrectos"

    return render_template("login.html", error=error)

@app.get("/health")
def health():
    return {
        "status": "ok",
        "application": "Inventario TI"
    }, 200


@app.get('/')
@login_required
def inicio():
    return render_template(
        'index.html',
        equipos=listar_equipos()
    )

@app.post("/logout")
@login_required
def logout():
    session.clear()
    return redirect(url_for("login"))


@app.post("/equipos")
@login_required
def crear_equipo():

    nombre = request.form.get('nombre', '').strip()
    tipo = request.form.get('tipo', '')
    estado = request.form.get('estado', '')
    if not nombre or tipo not in ('Computador', 'Servidor', 'Switch') or estado not in ('Activo', 'En mantenimiento', 'Retirado'):
        abort(400)
    with sqlite3.connect(DB) as conn:
        conn.execute('INSERT INTO equipos (nombre, tipo, estado) VALUES (?, ?, ?)', (nombre, tipo, estado))
    return redirect('/')

@app.post('/equipos/<int:equipo_id>/editar')
@login_required
def editar_equipo(equipo_id):
    nombre = request.form.get('nombre', '').strip()
    tipo = request.form.get('tipo', '')
    estado = request.form.get('estado', '')

    tipos_validos = ('Computador', 'Servidor', 'Switch')
    estados_validos = ('Activo', 'En mantenimiento', 'Retirado')

    if not nombre or len(nombre) > 100:
        abort(400)

    if tipo not in tipos_validos or estado not in estados_validos:
        abort(400)

    with sqlite3.connect(DB) as conn:
        conn.execute(
            """
            UPDATE equipos
            SET nombre = ?, tipo = ?, estado = ?
            WHERE id = ?
            """,
            (nombre, tipo, estado, equipo_id)
        )

    return redirect('/')

@app.post('/equipos/<int:equipo_id>/eliminar')
@login_required
def eliminar_equipo(equipo_id):
    with sqlite3.connect(DB) as conn:
        conn.execute('DELETE FROM equipos WHERE id = ?', (equipo_id,))
    return redirect('/')

if __name__ == '__main__':
    init_db()
    app.run(host='127.0.0.1', port=5000, debug=False)
