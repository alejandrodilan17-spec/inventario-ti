# Checklist de Preparación para Producción
## Sistema de Inventario TI

### 1. Objetivo

Evaluar el nivel de preparación del sistema Inventario TI
para su implementación en un entorno de producción.

La evaluación considera funcionalidad, seguridad,
calidad, rendimiento, despliegue, observabilidad
y recuperación ante incidentes.

### 2. Información general

Proyecto: Inventario TI
Institución: CUN
Asignatura: Refinamiento en Producción de Software
Fecha de evaluación: 29 de diciembre de 2026

Tecnologías:
- Python 3.14
- Flask
- SQLite
- Jinja2
- Flask-WTF
- Waitress
- Docker y Docker Compose
- GitHub Actions

### 3. Checklist de validación

| ID | Criterio | Estado | Evidencia |
|---|---|---|---|
| 01 | Inicio de sesión | Cumple | Prueba funcional |
| 02 | Registro de equipos | Cumple | Registro verificado |
| 03 | Consulta de inventario | Cumple | Interfaz validada |
| 04 | Edición de equipos | Cumple | Cambio de estado verificado |
| 05 | Eliminación de equipos | Cumple | Eliminación verificada |
| 06 | Cierre de sesión | Cumple | Redirección al login |
| 07 | Protección CSRF | Cumple | Tokens y pruebas |
| 08 | Consultas SQL seguras | Parcial | Consultas parametrizadas revisadas |
| 09 | Protección XSS | Parcial | Escape HTML verificado |
| 10 | Cabeceras HTTP | Cumple | Verificación con curl |
| 11 | Auditoría de dependencias | Cumple | pip-audit sin hallazgos conocidos |
| 12 | Pruebas automatizadas | Cumple | 8 pruebas aprobadas |
| 13 | Cobertura de código | Cumple | 92 % reportado |
| 14 | Análisis estático | Cumple | Ruff sin errores |
| 15 | Prueba de rendimiento | Parcial | 150 solicitudes, 0 fallos |
| 16 | Endpoint de salud | Cumple | HTTP 200 |
| 17 | Logs estructurados | Cumple | Registro JSON verificado |
| 18 | Dockerfile | Preparado | Archivo creado |
| 19 | Docker Compose | Preparado | compose.yaml creado |
| 20 | Persistencia SQLite | Pendiente | Volumen sin validar |
| 21 | Pipeline CI/CD | Pendiente | YAML sin ejecución remota |
| 22 | Respaldo y restauración | Pendiente | Procedimiento documentado |
| 23 | Prueba de rollback | Pendiente | Sin ejecución real |
| 24 | HTTPS y cookie Secure | Pendiente | Entorno local HTTP |
| 25 | Despliegue en producción | Pendiente | No ejecutado |

### 4. Resultados técnicos

Pruebas automatizadas:
- 8 pruebas aprobadas.
- 0 pruebas fallidas.
- Cobertura previamente reportada: 92 %.

Análisis estático:
- Herramienta: Ruff.
- Resultado: All checks passed!

Auditoría de dependencias:
- Herramienta: pip-audit.
- Vulnerabilidades conocidas detectadas: 0.

Prueba de rendimiento:
- Herramienta: Locust.
- Usuarios simulados: 5.
- Duración: 60 segundos.
- Solicitudes: 150.
- Fallos: 0.
- Tiempo promedio: 8 ms.
- Latencia p95: 14 ms.

Limitación:
La prueba de rendimiento solo incluyó
endpoints sin autenticación.

### 5. Riesgos pendientes

R1. Despliegue no validado:
No se ha construido ni ejecutado la imagen Docker.

R2. Persistencia no comprobada:
No se ha verificado la conservación de datos
después de recrear el contenedor.

R3. Recuperación no validada:
Existe documentación, pero falta ejecutar
una restauración controlada.

R4. Integración continua:
GitHub Actions está configurado,
pero no se ha ejecutado remotamente.

R5. Seguridad:
Faltan pruebas adicionales de XSS,
configuración HTTPS y revisión completa OWASP.

R6. Observabilidad:
Existen registros JSON, pero falta
monitoreo continuo y alertas.

### 6. Evaluación Go / No-Go

Resultado: NO-GO PARA PRODUCCIÓN.

Justificación:

La aplicación cumple las principales
funcionalidades del inventario y dispone
de controles iniciales de seguridad,
pruebas automatizadas y observabilidad.

Sin embargo, todavía existen actividades
pendientes relacionadas con despliegue,
persistencia, recuperación, HTTPS y CI/CD.

Por tanto, se considera apta para
demostraciones y pruebas académicas locales,
pero no se recomienda su publicación
en producción hasta cerrar los riesgos.

### 7. Acciones necesarias para obtener GO

1. Ejecutar Docker en un entorno autorizado.
2. Verificar persistencia de SQLite.
3. Ejecutar GitHub Actions satisfactoriamente.
4. Implementar HTTPS y cookies Secure.
5. Completar pruebas de seguridad.
6. Validar respaldo y restauración.
7. Ejecutar una prueba de rollback.
8. Documentar las evidencias.
9. Repetir el checklist de preparación.

### 8. Conclusión

El refinamiento del sistema Inventario TI
permitió mejorar su calidad, seguridad,
mantenibilidad y observabilidad.

Las pruebas realizadas demuestran
un funcionamiento satisfactorio
en el entorno académico local.

El sistema presenta avances importantes
hacia la preparación para producción.

No obstante, su aprobación definitiva
depende de completar las validaciones
operativas y de seguridad pendientes.