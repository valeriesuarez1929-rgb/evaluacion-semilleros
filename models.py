from sqlalchemy import column, true, integer, string ,float
from sqlalchemy.orm import declarative_base

base=declarative_base()
class lote(base):
 _tablename_="lotes"

 id=column(integer,primary_key=true,index=true)
nombre=column(string(100))
area=column(float)
descripcion=column(string(255))
cantidad=column(integer)