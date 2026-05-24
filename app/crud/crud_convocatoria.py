from app.crud.crud_base import CRUDBase
from app.models.domain import Convocatoria
from app.schemas.domain_schemas import ConvocatoriaCreate, ConvocatoriaUpdate
from sqlalchemy.ext.asyncio import AsyncSession

class CRUDConvocatoria(CRUDBase[Convocatoria, ConvocatoriaCreate, ConvocatoriaUpdate]):
    pass

convocatoria = CRUDConvocatoria(Convocatoria)
