# Arquitectura

## Base elegida

Un repositorio con frontend y backend. API y worker comparten el código necesario del backend, pero se ejecutan separados. Primera versión sin microservicios ni cola externa obligatoria.

## Estructura prevista

| Ruta | Responsabilidad |
| --- | --- |
| frontend/ | React, TypeScript y Vite |
| backend/ | FastAPI, dominio, persistencia, worker y pruebas (código en app/ por capas: api/ rutas HTTP, db/ conexión, models/ modelos; pruebas en tests/; migraciones en migrations/) |
| docs/ | Documentación y decisiones |
| .github/ | Plantillas y workflows reales cuando existan |
| compose.yaml | Entorno local cuando se implemente |

Las carpetas y archivos de aplicación se crean al inicializarlos.

## Responsabilidades

Frontend: presentación, navegación, formularios y API; nunca acceso directo a PostgreSQL.

API: entradas HTTP, autenticación, autorización y gestión de recursos. Sin bucle de monitorización dentro del servidor web.

Worker: selecciona monitores pendientes, comprueba destinos y persiste resultados e incidencias. Inicialmente un solo worker. Varios workers exigirán coordinación y exclusión explícitas.

PostgreSQL: persistencia, integridad y restricciones. SQLAlchemy para acceso y Alembic para migraciones.

## Modelo previsto

User, Monitor, CheckResult e Incident. Teams y Memberships llegan después.

Monitor ya existe (tabla monitors, primera migración): identificador UUID, nombre, URL, intervalo de 30 a 3600 s, timeout de 1 a 30 s, estado (pending, up, down o paused) e instante de creación con zona horaria. Los límites los aplica la base de datos con restricciones CHECK (docs/decisions/0001-limites-de-comprobacion.md). Todavía no tiene dueño: la relación con User llega con la autenticación.

La API expone GET /monitors (más recientes primero) y POST /monitors, con JSON en camelCase (docs/decisions/0002-contrato-api-monitores.md). Los esquemas de Pydantic (app/schemas/) están separados del modelo de base de datos. Sin autenticación ni paginación todavía.

## Reglas

- Separar rutas HTTP, lógica de negocio y persistencia.
- Centralizar cliente HTTP y controles de seguridad.
- Transacciones y restricciones para evitar estados incompatibles.
- Definir contratos, paginación y retención antes de publicar.
- Guardar instantes en UTC y definir la presentación local.
- Documentar política de programación, reintentos y recuperación tras reiniciar el worker.
- No almacenar cuerpos de respuestas externas sin necesidad explícita.

## Decisiones pendientes

Sesiones y protección asociada, umbrales, cliente HTTP, hosting, registro de imágenes, retención y diseño visual. Registrar decisiones importantes en docs/decisions/.
