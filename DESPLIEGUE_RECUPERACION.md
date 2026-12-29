# Plan de despliegue y recuperación
## Sistema de Inventario TI

### 1. Objetivo
Establecer el procedimiento para desplegar, respaldar y recuperar
la aplicación Inventario TI, desarrollada con Flask y SQLite.

### 2. Componentes tecnológicos
- Python 3.14
- Flask 3
- SQLite
- Waitress
- Docker
- Docker Compose
- Pytest
- Ruff
- GitHub Actions

### 3. Requisitos previos
- Equipo o servidor autorizado para ejecutar Docker.
- Docker Engine y Docker Compose disponibles.
- Código fuente de la aplicación.
- Variables de entorno configuradas.
- Espacio de almacenamiento para respaldos.

### 4. Procedimiento de despliegue

1. Obtener una copia autorizada del proyecto.
2. Verificar los archivos Dockerfile y compose.yaml.
3. Configurar SECRET_KEY, ADMIN_USER y ADMIN_PASSWORD_HASH
   mediante un mecanismo seguro.
4. Construir e iniciar la aplicación:

   docker compose up -d --build

5. Comprobar el estado del servicio:

   docker compose ps

6. Verificar el endpoint de salud:

   curl http://127.0.0.1:5000/health

Resultado esperado:
HTTP 200 y estado "ok".

### 5. Persistencia de datos

La base de datos SQLite se almacena en:

/data/inventario.db

El volumen Docker se denomina:

inventario_datos

Este volumen permite conservar la información cuando
se recrea el contenedor.

### 6. Procedimiento de respaldo

1. Identificar la base de datos activa.
2. Generar una copia consistente mediante la API de respaldo
   de SQLite.
3. Almacenar el respaldo fuera del volumen de producción.
4. Verificar que el respaldo pueda abrirse y consultarse.
5. Registrar la fecha y el resultado del respaldo.

No copiar directamente una base SQLite activa sin verificar
la consistencia de la copia.

### 7. Procedimiento de recuperación

1. Detener la aplicación de forma controlada.
2. Conservar una copia de la base de datos afectada.
3. Restaurar el respaldo validado en el volumen persistente.
4. Verificar los permisos de acceso al archivo.
5. Iniciar nuevamente la aplicación.
6. Comprobar el endpoint /health.
7. Validar el inicio de sesión y las operaciones CRUD.
8. Registrar el resultado de la recuperación.

### 8. Plan de reversión

Si una actualización presenta fallas:

1. Detener la versión afectada.
2. Recuperar la versión anterior del código o imagen.
3. Restaurar la base de datos únicamente si es necesario
   y existe un respaldo compatible.
4. Reiniciar la aplicación.
5. Ejecutar las validaciones funcionales.

### 9. Validaciones posteriores

- Aplicación disponible.
- Inicio de sesión correcto.
- Acceso no autorizado restringido.
- Registro de equipos funcional.
- Edición de equipos funcional.
- Eliminación de equipos funcional.
- Protección CSRF activa.
- Persistencia de información verificada.

### 10. Evidencias del proyecto

Resultados obtenidos durante el desarrollo:

- 8 pruebas automatizadas aprobadas.
- Cobertura de código previamente reportada: 92 %.
- Prueba Locust: 150 solicitudes, 0 fallos.
- Tiempo promedio de respuesta: 8 ms.
- Endpoint /health validado con HTTP 200.

La prueba de carga fue local y solo incluyó endpoints
sin autenticación.

### 11. Limitaciones

- El despliegue mediante Docker todavía no ha sido ejecutado.
- GitHub Actions está configurado, pero no se ha ejecutado
  en un repositorio remoto.
- La recuperación de SQLite todavía debe validarse.
- La aplicación requiere una revisión adicional de seguridad
  antes de utilizarse en producción.

  ### 12. Observabilidad y monitoreo

La aplicación implementa registros estructurados en
formato JSON para las solicitudes HTTP.

Cada registro contiene:

- Fecha y hora en formato UTC.
- Nivel de severidad.
- Evento registrado.
- Método HTTP.
- Ruta solicitada.
- Código de respuesta HTTP.

Se verificó el funcionamiento mediante una solicitud
GET al endpoint /health.

Resultado obtenido:

- HTTP 200 OK.
- Evento: solicitud_http.
- Nivel: INFO.
- Ruta: /health.
- Estado HTTP: 200.

La implementación permite identificar solicitudes
y facilitar el diagnóstico básico de incidentes.

Limitación: todavía debe complementarse con
registro específico de errores y monitoreo continuo.