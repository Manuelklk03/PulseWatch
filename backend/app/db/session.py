import os
from collections.abc import Iterator
from functools import lru_cache

from sqlalchemy import Engine, create_engine
from sqlalchemy.orm import Session


# lru_cache hace que el motor se cree una sola vez y se reutilice.
# Se crea al pedirlo y no al importar, para que las partes de la aplicación que
# no usan la base de datos (como /health) funcionen sin DATABASE_URL.
@lru_cache
def get_engine() -> Engine:
    url = os.environ.get("DATABASE_URL")
    if url is None:
        raise RuntimeError(
            "Falta la variable de entorno DATABASE_URL. "
            "Ejecuta con: uv run --env-file ../.env ..."
        )
    return create_engine(url)


# Una sesión por petición: se abre al empezar, se entrega a la ruta y se cierra
# al terminar, aunque la ruta falle. FastAPI usa esta función como "dependencia".
def get_session() -> Iterator[Session]:
    with Session(get_engine()) as session:
        yield session
