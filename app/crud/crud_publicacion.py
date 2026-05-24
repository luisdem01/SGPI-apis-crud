from app.crud.crud_base import CRUDBase
from app.models.domain import Publicacion
from app.schemas.domain_schemas import PublicacionCreate, PublicacionUpdate
from sqlalchemy.ext.asyncio import AsyncSession

class CRUDPublicacion(CRUDBase[Publicacion, PublicacionCreate, PublicacionUpdate]):
    pass

publicacion = CRUDPublicacion(Publicacion)
