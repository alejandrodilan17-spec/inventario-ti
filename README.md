# Inventario TI - prototipo inicial (Fase 1)

Proyecto académico de Refinamiento en Producción de Software, CUN.

## Ejecutar

```bash
python -m venv .venv
# Windows PowerShell: .\.venv\Scripts\Activate.ps1
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
python app.py
```
Abrir http://127.0.0.1:5000

## Alcance de esta versión
- Alta, listado y eliminación de equipos.
- Base de datos SQLite local creada al iniciar mediante `python app.py`.
- No incluye todavía edición, autenticación, pruebas, CI/CD, Docker ni despliegue productivo.
- **No exponer a internet ni usar datos corporativos reales.**

## Próximas fases
Refactorización modular, autenticación, protección CSRF, pruebas automatizadas, auditoría OWASP, CI/CD, Docker y observabilidad.
