from typing import Annotated

from fastapi import Depends
from sqlalchemy.orm import Session

from app.db.session import get_session

# Un alias para no repetir Annotated[Session, Depends(get_session)] en cada ruta.
# Una ruta que declare "session: SessionDep" recibe una sesión de base de datos.
SessionDep = Annotated[Session, Depends(get_session)]
