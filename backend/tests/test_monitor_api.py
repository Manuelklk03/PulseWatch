import uuid
from datetime import UTC, datetime

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.models import Monitor


def create_payload(**overrides: object) -> dict[str, object]:
    payload: dict[str, object] = {
        "name": "Web principal",
        "url": "https://example.com",
        "intervalSeconds": 60,
    }
    payload.update(overrides)
    return payload


def test_create_monitor_returns_201_with_the_saved_monitor(
    api_client: TestClient,
) -> None:
    response = api_client.post("/monitors", json=create_payload(name="  Web  "))

    assert response.status_code == 201
    body = response.json()
    uuid.UUID(body["id"])
    assert body["name"] == "Web"
    assert body["url"] == "https://example.com"
    assert body["intervalSeconds"] == 60
    assert body["timeoutSeconds"] == 10
    assert body["status"] == "pending"
    assert body["createdAt"]


def test_list_monitors_returns_newest_first(
    api_client: TestClient, session: Session
) -> None:
    # Fechas explícitas: dentro de una transacción, now() vale lo mismo para todas
    # las filas, así que no sirve para comprobar el orden.
    for name, day in [("Antiguo", 1), ("Reciente", 2)]:
        session.add(
            Monitor(
                name=name,
                url="https://example.com",
                interval_seconds=60,
                created_at=datetime(2026, 1, day, tzinfo=UTC),
            )
        )
    session.flush()

    response = api_client.get("/monitors")

    assert response.status_code == 200
    assert [monitor["name"] for monitor in response.json()] == ["Reciente", "Antiguo"]


def test_a_created_monitor_appears_in_the_list(api_client: TestClient) -> None:
    created = api_client.post("/monitors", json=create_payload()).json()

    listed = api_client.get("/monitors").json()

    assert [monitor["id"] for monitor in listed] == [created["id"]]


def test_list_monitors_is_empty_when_there_are_none(api_client: TestClient) -> None:
    response = api_client.get("/monitors")

    assert response.status_code == 200
    assert response.json() == []


@pytest.mark.parametrize(
    "overrides",
    [
        {"name": "   "},
        {"url": "ftp://example.com"},
        {"url": "https://usuario:clave@example.com"},
        {"intervalSeconds": 29},
        {"timeoutSeconds": 31},
        {"status": "up"},
    ],
)
def test_invalid_payloads_are_rejected_and_nothing_is_saved(
    api_client: TestClient, overrides: dict[str, object]
) -> None:
    response = api_client.post("/monitors", json=create_payload(**overrides))

    assert response.status_code == 422
    assert api_client.get("/monitors").json() == []
