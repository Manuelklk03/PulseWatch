from collections.abc import Sequence

from fastapi import APIRouter
from sqlalchemy import select

from app.api.deps import SessionDep
from app.models import Monitor
from app.schemas import MonitorCreate, MonitorRead

router = APIRouter(prefix="/monitors", tags=["monitors"])


@router.get("", response_model=list[MonitorRead])
def list_monitors(session: SessionDep) -> Sequence[Monitor]:
    statement = select(Monitor).order_by(Monitor.created_at.desc(), Monitor.id)
    return session.scalars(statement).all()


@router.post("", response_model=MonitorRead, status_code=201)
def create_monitor(payload: MonitorCreate, session: SessionDep) -> Monitor:
    monitor = Monitor(**payload.model_dump())
    session.add(monitor)
    session.commit()
    session.refresh(monitor)
    return monitor
