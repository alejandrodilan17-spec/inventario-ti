# Comparativa Antes vs. Después
## Sistema de Inventario TI

### 1. Objetivo

Documentar las mejoras implementadas durante el
refinamiento del sistema Inventario TI, utilizando
resultados verificables de calidad, seguridad,
rendimiento y observabilidad.

### 2. Resultados comparativos

| Indicador | Estado inicial | Estado refinado |
|---|---|---|
| Cobertura de pruebas | Sin medición inicial | 92 % |
| Pruebas automatizadas | Sin suite documentada | 8 aprobadas |
| Calidad del código | Sin reporte inicial disponible | Ruff: 0 errores |
| Vulnerabilidades conocidas | Sin auditoría inicial | 0 detectadas con pip-audit |
| Rendimiento | Sin medición inicial | 150 solicitudes, 0 fallos |
| Latencia p95 | Sin medición inicial | 14 ms, prueba local |
| Seguridad HTTP | Sin evidencia inicial | CSP y cabeceras implementadas |
| Observabilidad | Sin evidencia inicial | Logs JSON y /health |

### 3. Análisis de resultados

La aplicación incorporó mecanismos de autenticación,
protección CSRF, validación de entradas y consultas
SQL parametrizadas.

Las pruebas automatizadas permiten verificar
las operaciones principales del inventario.

La prueba de rendimiento registró 150 solicitudes
sin fallos, utilizando cinco usuarios simulados
durante 60 segundos.

La aplicación también incorpora cabeceras HTTP
de seguridad y registros estructurados JSON.

### 4. Limitaciones

No se dispone de mediciones iniciales completas,
por lo que no es posible calcular porcentajes
reales de mejora para todos los indicadores.

La prueba de carga se ejecutó localmente y
únicamente sobre endpoints sin autenticación.

El despliegue mediante Docker y la ejecución
remota de GitHub Actions siguen pendientes.

### 5. Conclusión

El refinamiento permitió incorporar controles
de calidad, seguridad y observabilidad verificables.

Sin embargo, todavía se requieren validaciones
de despliegue, recuperación y seguridad adicionales
antes de considerar la aplicación lista para producción.