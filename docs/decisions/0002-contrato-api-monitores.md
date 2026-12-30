# 0002 — Contrato de la API de monitores

Fecha: 2026-12-30
Estado: aceptada

## Problema

El frontend usa nombres en camelCase (intervalSeconds) y el backend en Python usa snake_case (interval_seconds). Hay que fijar qué viaja en el JSON antes de conectar ambos. También hay que decidir qué se valida de la URL al crear un monitor.

## Opciones

- JSON en snake_case: natural en Python, pero el frontend tendría que traducir cada campo.
- JSON en camelCase mediante alias de Pydantic: el frontend no traduce nada y el código Python sigue en snake_case.

## Decisión

JSON en camelCase. Implementada por Manuel a partir de la propuesta de Claude.

Al crear un monitor solo se comprueba la forma de la URL: http o https, con servidor, sin espacios y sin usuario ni contraseña. Los campos que decide el sistema (id, status, createdAt) se rechazan si el cliente los envía.

## Consecuencias

- El control de destinos de docs/security.md (redes internas, resolución DNS, redirecciones) sigue pendiente y debe aplicarse al comprobar el monitor, antes de publicar nada.
- La API no tiene autenticación, dueño del monitor ni paginación: solo es válida en local.

## Verificación

Pruebas de los esquemas y de las rutas GET y POST /monitors contra PostgreSQL.
