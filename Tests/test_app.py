import os
import sqlite3

import pytest
from werkzeug.security import generate_password_hash


@pytest.fixture
def cliente(tmp_path, monkeypatch):
    # Configuración de credenciales de prueba
    monkeypatch.setenv("SECRET_KEY", "clave-temporal-solo-para-pruebas")
    monkeypatch.setenv("ADMIN_USER", "admin")
    monkeypatch.setenv(
        "ADMIN_PASSWORD_HASH",
        generate_password_hash("PruebaSegura123!")
    )

    # Importar la aplicación después de configurar las variables
    import app as modulo

    # Base de datos temporal para no modificar el inventario real
    db_temporal = tmp_path / "inventario_test.db"
    monkeypatch.setattr(modulo, "DB", str(db_temporal))

    modulo.init_db()
    modulo.app.config["TESTING"] = True
    modulo.app.config["WTF_CSRF_ENABLED"] = False

    with modulo.app.test_client() as cliente:
        yield cliente


def test_acceso_sin_autenticacion(cliente):
    respuesta = cliente.get("/")

    assert respuesta.status_code == 302
    assert "/login" in respuesta.headers["Location"]


def test_pantalla_login(cliente):
    respuesta = cliente.get("/login")

    assert respuesta.status_code == 200
    assert b"Inventario TI" in respuesta.data


def test_login_incorrecto(cliente):
    respuesta = cliente.post(
        "/login",
        data={
            "usuario": "admin",
            "password": "incorrecta"
        },
        follow_redirects=True
    )

    assert respuesta.status_code == 200
    assert b"Usuario o contrase" in respuesta.data


def test_login_correcto(cliente):
    respuesta = cliente.post(
        "/login",
        data={
            "usuario": "admin",
            "password": "PruebaSegura123!"
        },
        follow_redirects=True
    )

    assert respuesta.status_code == 200
    assert b"Equipos registrados" in respuesta.data


def test_csrf_sin_token(cliente):
    from app import app

    app.config["WTF_CSRF_ENABLED"] = True

    try:
        respuesta = cliente.post(
            "/equipos",
            data={
                "nombre": "PRUEBA-CSRF",
                "tipo": "Servidor",
                "estado": "Activo"
            }
        )

        assert respuesta.status_code == 400

    finally:
        app.config["WTF_CSRF_ENABLED"] = False

def test_registrar_equipo(cliente):
    from app import DB

    with cliente.session_transaction() as sesion:
        sesion["usuario"] = "admin"

    respuesta = cliente.post(
        "/equipos",
        data={
            "nombre": "PC-TEST-001",
            "tipo": "Computador",
            "estado": "Activo"
        }
    )

    assert respuesta.status_code == 302

    with sqlite3.connect(DB) as conn:
        equipo = conn.execute(
            "SELECT nombre FROM equipos WHERE nombre = ?",
            ("PC-TEST-001",)
        ).fetchone()

    assert equipo is not None


def test_editar_equipo(cliente):
    import app as modulo

    with cliente.session_transaction() as sesion:
        sesion["usuario"] = "admin"

    with sqlite3.connect(modulo.DB) as conn:
        cursor = conn.execute(
            """
            INSERT INTO equipos (nombre, tipo, estado)
            VALUES (?, ?, ?)
            """,
            ("SRV-TEST-002", "Servidor", "Activo")
        )
        equipo_id = cursor.lastrowid

    respuesta = cliente.post(
        f"/equipos/{equipo_id}/editar",
        data={
            "nombre": "SRV-TEST-002",
            "tipo": "Servidor",
            "estado": "En mantenimiento"
        }
    )

    assert respuesta.status_code == 302

    with sqlite3.connect(modulo.DB) as conn:
        equipo = conn.execute(
            "SELECT estado FROM equipos WHERE id = ?",
            (equipo_id,)
        ).fetchone()

    assert equipo[0] == "En mantenimiento"


def test_eliminar_equipo(cliente):
    import app as modulo

    with cliente.session_transaction() as sesion:
        sesion["usuario"] = "admin"

    with sqlite3.connect(modulo.DB) as conn:
        cursor = conn.execute(
            """
            INSERT INTO equipos (nombre, tipo, estado)
            VALUES (?, ?, ?)
            """,
            ("SW-TEST-002", "Switch", "Activo")
        )
        equipo_id = cursor.lastrowid

    respuesta = cliente.post(
        f"/equipos/{equipo_id}/eliminar"
    )

    assert respuesta.status_code == 302

    with sqlite3.connect(modulo.DB) as conn:
        equipo = conn.execute(
            "SELECT id FROM equipos WHERE id = ?",
            (equipo_id,)
        ).fetchone()

    assert equipo is None       