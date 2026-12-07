from pydantic import BaseModel,Field
from.schemas import loteNuevo

class loteNuevo (BaseModel):
    nombre_cultivo:str=Field(min_length=1,max_length=80)

class Lote(loteNuevo):
    id:int
   
