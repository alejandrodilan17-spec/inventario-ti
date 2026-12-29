# Auditoría de Seguridad
## Sistema de Inventario TI

### 1. Objetivo

Evaluar los controles de seguridad implementados en la
aplicación Inventario TI, utilizando como referencia
OWASP Top 10 y buenas prácticas de desarrollo seguro.

### 2. Tecnologías evaluadas

- Python 3.14
- Flask 3
- Flask-WTF
- SQLite
- Werkzeug
- pip-audit

### 3. Controles de seguridad

| Control | Estado |
|---|---|
| Autenticación de usuarios | Implementado |
| Contraseñas almacenadas mediante hash | Implementado |
| Protección CSRF | Validado |
| Restricción de rutas sin autenticación | Validado |
| Validación de entradas | Parcial |
| Prevención de inyección SQL | Validación parcial: INSERT, UPDATE y DELETE utilizan consultas parametrizadas |
| Prevención de XSS | Escape automático de Jinja2 verificado en index.html; prueba funcional pendiente |
| Cabeceras HTTP de seguridad | Implementadas y verificadas mediante curl: CSP, X-Frame-Options, X-Content-Type-Options y Referrer-Policy |
| Gestión segura de sesiones | Parcial |

### 4. Auditoría de dependencias

Herramienta utilizada: pip-audit.

Comando ejecutado:

python -m pip_audit -r requirements.txt

Resultado:

No known vulnerabilities found

Vulnerabilidades conocidas detectadas: 0.

La auditoría corresponde a las dependencias declaradas
en requirements.txt en el momento de la ejecución.

### 5. Pruebas de seguridad realizadas

- Acceso sin autenticación: restringido.
- Credenciales incorrectas: rechazadas.
- Inicio de sesión correcto: validado.
- Protección CSRF: petición sin token rechazada.
- Cierre de sesión: validado.

### 6. Riesgos pendientes

- Revisar cabeceras HTTP de seguridad.
- Comprobar protección frente a XSS.
- Revisar consultas SQL parametrizadas.
- Verificar configuración segura de cookies.
- Completar evaluación OWASP Top 10.
- Realizar una segunda auditoría después de
  cualquier actualización de dependencias.

### 7. Conclusión

La aplicación cuenta con controles iniciales de
autenticación, autorización y protección CSRF.

La auditoría de dependencias no identificó
vulnerabilidades conocidas.

Sin embargo, todavía se requiere completar
la revisión de seguridad del código antes
de considerar la aplicación lista para producción.