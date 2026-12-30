# Calidad, tests y DevSecOps

## Herramientas

| Control | Herramienta |
| --- | --- |
| Lint JS/TS y React | ESLint |
| Formato frontend y documentos compatibles | Prettier |
| Tipos frontend | TypeScript |
| Lint y formato Python | Ruff |
| Tipos Python | mypy |
| Lógica y componentes frontend | Vitest y Testing Library |
| Backend unitario e integración | pytest |
| Recorridos reales | Playwright |
| Análisis y cobertura importada | SonarQube Cloud |

ESLint y Prettier tienen responsabilidades diferentes. Evitar reglas de formato de ESLint incompatibles con Prettier. Documentar scripts solo después de crearlos y comprobarlos.

## Scripts del frontend

Desde frontend/, comprobados el 2026-11-05:

| Script | Función |
| --- | --- |
| npm run dev | Servidor de desarrollo de Vite |
| npm run lint | ESLint |
| npm run format | Prettier reescribe los archivos |
| npm run format:check | Prettier solo comprueba el formato |
| npm run build | Comprobación de tipos con tsc y compilación con Vite |
| npm test | Vitest: ejecuta todas las pruebas una vez |
| npm run test:watch | Vitest en modo vigilancia, para desarrollar |

Vitest está configurado (entorno jsdom, Testing Library y matchers de jest-dom en src/test/setup.ts) y hay pruebas junto a los componentes (EmptyState, MonitorCard, MonitorForm, MonitorsPage y la validación del formulario, 31 pruebas, con user-event para simular clics), que ejecuta la CI. Sin cobertura medida todavía.

## Scripts del backend

Desde backend/, comprobados el 2026-11-21 con Python 3.13.7:

| Comando | Función |
| --- | --- |
| uv sync --locked | Instala las dependencias exactas de uv.lock |
| uv run ruff check . | Lint con Ruff |
| uv run ruff format --check . | Comprueba el formato con Ruff |
| uv run mypy | Tipos en modo estricto sobre app y tests |
| uv run --env-file ../.env pytest | Pruebas. Las del modelo necesitan PostgreSQL arrancado y las migraciones aplicadas |
| uv run --env-file ../.env alembic upgrade head | Aplica las migraciones |
| uv run --env-file ../.env alembic check | Falla si los modelos tienen cambios sin migración |
| uv run uvicorn app.main:app --reload | Arranca la API en local (http://127.0.0.1:8000, documentación en /docs) |

Hay 36 pruebas: /health, el modelo Monitor, los esquemas y las rutas GET y POST /monitors. Las que usan la base de datos trabajan contra PostgreSQL real dentro de una transacción que se deshace al terminar. La CI del backend (.github/workflows/backend-ci.yml) levanta un PostgreSQL de servicio, aplica las migraciones, comprueba que se pueden deshacer y volver a aplicar, y ejecuta ruff, mypy, alembic check y pytest. alembic check no compara las restricciones CHECK: de esas se encargan las pruebas. Sin cobertura medida todavía.

## Pruebas significativas

Unitarias: umbrales, timeout, apertura/cierre de incidencias y fórmula de disponibilidad.

Integración: API, PostgreSQL aislado, migraciones, permisos y consistencia transaccional.

E2E: crear monitor, consultar historial, simular caída y recuperación con un servicio controlado.

Seguridad: acceso entre usuarios, destinos prohibidos, IPv6, redirecciones y límites.

Sin dependencia de webs públicas. Controlar reloj y red en las pruebas que lo necesiten. No reproducir solo detalles de implementación para aumentar cobertura.

## CI prevista

PR hacia main y push a main: instalación reproducible, lint, formato, tipos, tests y cobertura, build y construcción Docker. Añadir E2E al existir un recorrido ejecutable.

### Estado actual

Existe el workflow .github/workflows/frontend-ci.yml: npm ci, lint, format:check, npm test y build del frontend (tipos incluidos en el build), con Node 24, permisos de solo lectura y concurrencia que cancela ejecuciones antiguas. Se activa en PR hacia cualquier rama (las de tarea van hacia ramas de integración) y en push a main, cuando cambia frontend/ o el propio workflow. Existe también .github/workflows/backend-ci.yml para el backend. Faltan la cobertura de ambos, la construcción Docker y SonarQube. Las acciones usan tags de versión mayor (checkout v7 y setup-node v7); fijarlas por SHA queda pendiente (ver DevSecOps); la acción setup-uv del backend ya está fijada por SHA.

Los controles deben ejecutarse sobre el commit vigente de la PR. Fallos no se ocultan con continue-on-error en checks obligatorios.

## SonarQube

Analizar frontend y backend e importar informes reales de cobertura. Definir condiciones del Quality Gate y exclusiones justificadas. Hacer obligatorio el resultado una vez conectado y verificado. Enviar un análisis no demuestra que el gate esté superado.

No inventar porcentajes de cobertura. Acordar umbrales cuando haya una base medible y proteger especialmente el código nuevo y las reglas críticas.

## DevSecOps

Configurar revisión de dependencias, detección de secretos y análisis de imágenes cuando existan esos artefactos. Clasificar hallazgos y justificar excepciones. Permisos mínimos de workflows; secretos de despliegue fuera de PR no confiables. Fijar acciones y dependencias de forma reproducible, con un procedimiento de actualización.

## Terminado

Criterios cumplidos, pruebas apropiadas superadas, documentación actualizada, diff revisado y limitaciones explícitas. Para documentación: enlaces, comandos y coherencia; no build inexistente.
