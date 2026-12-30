import pytest
from pydantic import ValidationError

from app.schemas import MonitorCreate


def build_payload(**overrides: object) -> dict[str, object]:
    payload: dict[str, object] = {
        "name": "Web principal",
        "url": "https://example.com",
        "intervalSeconds": 60,
    }
    payload.update(overrides)
    return payload


def test_accepts_a_valid_payload_and_applies_the_default_timeout() -> None:
    monitor = MonitorCreate.model_validate(build_payload())

    assert monitor.name == "Web principal"
    assert monitor.url == "https://example.com"
    assert monitor.interval_seconds == 60
    assert monitor.timeout_seconds == 10


def test_strips_spaces_around_name_and_url() -> None:
    monitor = MonitorCreate.model_validate(
        build_payload(name="  Web  ", url=" https://example.com ")
    )

    assert monitor.name == "Web"
    assert monitor.url == "https://example.com"


@pytest.mark.parametrize(
    "url",
    [
        "example.com",
        "ftp://example.com",
        "http://",
        "https://usuario:clave@example.com",
        "https://exa mple.com",
        "https://example.com/" + "a" * 2048,
    ],
)
def test_rejects_invalid_urls(url: str) -> None:
    with pytest.raises(ValidationError):
        MonitorCreate.model_validate(build_payload(url=url))


@pytest.mark.parametrize(
    "field, value",
    [
        ("name", "   "),
        ("intervalSeconds", 29),
        ("intervalSeconds", 3601),
        ("timeoutSeconds", 0),
        ("timeoutSeconds", 31),
    ],
)
def test_rejects_values_outside_the_limits(field: str, value: object) -> None:
    with pytest.raises(ValidationError):
        MonitorCreate.model_validate(build_payload(**{field: value}))


def test_accepts_the_limits_themselves() -> None:
    low = MonitorCreate.model_validate(
        build_payload(intervalSeconds=30, timeoutSeconds=1)
    )
    high = MonitorCreate.model_validate(
        build_payload(intervalSeconds=3600, timeoutSeconds=30)
    )

    assert (low.interval_seconds, low.timeout_seconds) == (30, 1)
    assert (high.interval_seconds, high.timeout_seconds) == (3600, 30)


@pytest.mark.parametrize("extra", ["status", "id", "createdAt"])
def test_rejects_fields_the_client_must_not_set(extra: str) -> None:
    with pytest.raises(ValidationError):
        MonitorCreate.model_validate(build_payload(**{extra: "x"}))


def test_requires_camel_case_names() -> None:
    with pytest.raises(ValidationError):
        MonitorCreate.model_validate(
            {"name": "Web", "url": "https://example.com", "interval_seconds": 60}
        )
