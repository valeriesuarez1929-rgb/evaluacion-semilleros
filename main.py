from fastapi.middleware.cors import CORSMiddleware

from fastapi import FastAPI
from pydantic import BaseModel
from db import conectar

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

class Lote(BaseModel):
    nombre_cultivo: str
    area_m2: float
    descripcion: str
    cantidad_semillas: int


@app.get("/")
def inicio():
    return {"mensaje": "API funcionando"}



@app.post("/api/lotes")
def crear_lote(lote: Lote):

    conn = conectar()
    cur = conn.cursor()

    sql = """
    INSERT INTO lotes
    (nombre_cultivo, area_m2, descripcion, cantidad_semillas)
    VALUES (%s,%s,%s,%s)
    """

    cur.execute(
        sql,
        (
            lote.nombre_cultivo,
            lote.area_m2,
            lote.descripcion,
            lote.cantidad_semillas
        )
    )

    conn.commit()

    cur.close()
    conn.close()

    return {"mensaje": "Lote creado correctamente"}



@app.get("/api/lotes")
def listar_lotes():

    conn = conectar()
    cur = conn.cursor()

    cur.execute("SELECT * FROM lotes")

    datos = cur.fetchall()

    cur.close()
    conn.close()

    return datos



@app.delete("/api/lotes/{id}")
def eliminar_lote(id: int):

    conn = conectar()
    cur = conn.cursor()

    cur.execute(
        "DELETE FROM lotes WHERE id=%s",
        (id,)
    )

    conn.commit()

    cur.close()
    conn.close()

    return {"mensaje": "Lote eliminado"}