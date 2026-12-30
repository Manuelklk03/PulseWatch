import uuid
from datetime import datetime
from typing import Annotated
from urllib.parse import urlsplit

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    StringConstraints,
    field_validator,
)
from pydantic.alias_generators import to_camel

from app.models.monitor import (
    DEFAULT_TIMEOUT_SECONDS,
    MAX_INTERVAL_SECONDS,
    MAX_TIMEOUT_SECONDS,
    MIN_INTERVAL_SECONDS,
    MIN_TIMEOUT_SECONDS,
    MonitorStatus,
)


class ApiModel(BaseModel):
    model_config = ConfigDict(alias_generator=to_camel)


class MonitorCreate(ApiModel):
    # extra="forbid": cualquier campo que no esté aquí (como "status" o "id") se
    # rechaza con un 422, para que el cliente no fije lo que decide el sistema.
    model_config = ConfigDict(extra="forbid")

    name: Annotated[
        str,
        StringConstraints(
            min_length=1,
            max_length=100,
            strip_whitespace=True,
        ),
    ]

    url: Annotated[str, Field(max_length=2048)]

    interval_seconds: Annotated[
        int,
        Field(ge=MIN_INTERVAL_SECONDS, le=MAX_INTERVAL_SECONDS),
    ]

    timeout_seconds: Annotated[
        int,
        Field(ge=MIN_TIMEOUT_SECONDS, le=MAX_TIMEOUT_SECONDS),
    ] = DEFAULT_TIMEOUT_SECONDS

    # Esto solo comprueba la FORMA de la dirección. El control de destinos
    # (redes internas, DNS, redirecciones) de docs/security.md se aplica al
    # comprobar el monitor, no al crearlo, y sigue pendiente.

    @field_validator("url")
    @classmethod
    def validate_url(cls, value: str) -> str:
        value = value.strip()
        if any(character.isspace() for character in value):
            raise ValueError("la dirección no puede contener espacios")
        parts = urlsplit(value)
        if parts.scheme not in ("http", "https"):
            raise ValueError("solo se admiten direcciones http o https")
        if not parts.hostname:
            raise ValueError("la dirección debe incluir un servidor")
        if parts.username is not None or parts.password is not None:
            raise ValueError("la dirección no puede incluir usuario ni contraseña")
        return value


class MonitorRead(ApiModel):
    model_config = ConfigDict(from_attributes=True, validate_by_name=True)

    id: uuid.UUID
    name: str
    url: str
    interval_seconds: int
    timeout_seconds: int
    status: MonitorStatus
    created_at: datetime
