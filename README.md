<h1 align="center">PulseWatch</h1>
<p align="center"><strong>Monitorización HTTP de webs y APIs</strong></p>

[![CI frontend](https://github.com/Manuelklk03/PulseWatch/actions/workflows/frontend-ci.yml/badge.svg?branch=main)](https://github.com/Manuelklk03/PulseWatch/actions/workflows/frontend-ci.yml)
[![CI backend](https://github.com/Manuelklk03/PulseWatch/actions/workflows/backend-ci.yml/badge.svg?branch=main)](https://github.com/Manuelklk03/PulseWatch/actions/workflows/backend-ci.yml)
![Licencia Sin especificar](https://img.shields.io/badge/Licencia-Sin%20especificar-666666?style=flat-square)
![React 19.3](https://img.shields.io/badge/React-19.3-149ECA?style=flat-square&logo=react)
![TypeScript 6.0](https://img.shields.io/badge/TypeScript-6.0-3178C6?style=flat-square&logo=typescript)
![Python 3.13+](https://img.shields.io/badge/Python-3.13%2B-3776AB?style=flat-square&logo=python)
![FastAPI 0.165+](https://img.shields.io/badge/FastAPI-0.165%2B-009688?style=flat-square&logo=fastapi)
![PostgreSQL 18](https://img.shields.io/badge/PostgreSQL-18-4169E1?style=flat-square&logo=postgresql)
![Docker Base de datos](https://img.shields.io/badge/Docker-Base%20de%20datos-2496ED?style=flat-square&logo=docker)

## El producto

PulseWatch está pensado para registrar destinos HTTP, consultar disponibilidad y tiempos de respuesta, y detectar cuándo empieza y termina una incidencia. La API y el proceso de comprobación se diseñan como procesos separados.

## Estado y rumbo

| Parte | Estado en `main` |
| --- | --- |
| Interfaz | Listado y formulario sobre datos de ejemplo. |
| API | Endpoint de salud `GET /health`. |
| Datos | PostgreSQL 18 en Compose, modelo `Monitor` y primera migración con Alembic. |
| Calidad | CI separada para frontend y backend, con pruebas sobre PostgreSQL en el backend. |

El siguiente paso es la **API de monitores**. El primer recorrido útil conectará el alta con la base de datos, el worker ejecutará una comprobación y la interfaz mostrará el resultado. Alertas, equipos y páginas públicas de estado quedan para fases posteriores. [PR #22](../../pull/22) · [Estado actual](docs/STATUS.md) · [Roadmap](docs/roadmap.md)

## Probar la base

Para probar la interfaz en PowerShell:

```powershell
Set-Location frontend
npm.cmd ci
npm.cmd run dev
```

El arranque de PostgreSQL, la configuración de la API y las migraciones se describen en la guía del entorno. [Entorno local](docs/deployment.md) · [Arquitectura](docs/architecture.md) · [Seguridad](docs/security.md)
