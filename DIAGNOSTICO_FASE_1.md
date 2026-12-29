# Fase 1: Diagnóstico técnico y línea base

**Sistema:** Inventario TI (MVP académico). **Estado:** prototipo inicial, no apto para producción.

## Ficha técnica
- Backend: Python y Flask.
- Persistencia: SQLite.
- Interfaz: HTML renderizado por Flask.
- Funcionalidades iniciales: crear, listar y eliminar equipos.
- Flujo: navegador -> Flask -> SQLite.

## Hallazgos iniciales (revisión del código, no escaneo automatizado)

| ID | Hallazgo verificable | Riesgo | Prioridad | Mitigación propuesta |
|---|---|---|---|---|
| H1 | No existe autenticación ni autorización | Acceso no autorizado | Crítica | Login, sesiones y control de roles |
| H2 | Formularios POST sin token CSRF | Solicitudes no deseadas | Alta | Protección CSRF |
| H3 | Sin suite de pruebas ni reporte de cobertura | Regresiones | Alta | Pytest y cobertura |
| H4 | Configuración y ruta SQLite definidas en código | Baja portabilidad | Media | Variables de entorno y fábrica de app |
| H5 | Sin logs estructurados ni endpoint /health | Diagnóstico operativo difícil | Media | Logging JSON y health check |
| H6 | Sin pipeline CI/CD ni Dockerfile | Despliegue manual no reproducible | Alta | GitHub Actions y Docker |
| H7 | Sin edición de equipos ni validación avanzada | Funcionalidad limitada | Media | CRUD completo y validaciones |

## Métricas de línea base
No se han ejecutado herramientas de cobertura, análisis estático, auditoría de dependencias o carga. Sus resultados están **pendientes de medición**, y no deben presentarse como cero ni como valores reales.

| Métrica | Línea base |
|---|---|
| Cobertura de pruebas | No medida; no existen pruebas |
| Alertas de linter | Pendiente de ejecutar Ruff |
| Vulnerabilidades de dependencias | Pendiente de ejecutar pip-audit |
| Latencia p95 / RPS / errores | Pendiente de prueba con Locust o k6 |
| Pipeline | No implementado |
| Endpoint /health | No implementado |

## Evidencias por recopilar
1. Captura de la aplicación ejecutándose y registros de prueba.
2. Resultado de `ruff check .` tras instalar Ruff.
3. Resultado de `pip-audit` tras instalar pip-audit.
4. Registro de commit de la versión inicial en Git.
5. Posteriormente, reportes de cobertura y rendimiento para comparar.

## Consideración académica
Esta es una base inicial y un diagnóstico manual. Los resultados automáticos y la comparación antes/después deben obtenerse mediante ejecuciones reales antes de la entrega final.
