"""API de incubación: registra lecturas de una incubadora y avisa si la temperatura sale del rango."""
import os

import psycopg
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

APP_VERSION = os.getenv("APP_VERSION", "dev")
TEMP_MIN = 36.5
TEMP_MAX = 38.0

app = FastAPI(title="API de incubación")


class Lectura(BaseModel):
    temperatura: float
    humedad: float


def hay_alerta(temperatura: float) -> bool:
    """True si la temperatura está fuera del rango seguro."""
    return temperatura < TEMP_MIN or temperatura > TEMP_MAX


def conectar():
    # El host es el NOMBRE del servicio de Compose ("db"); en AWS será el endpoint de RDS.
    return psycopg.connect(
        host=os.getenv("POSTGRES_HOST", "db"),
        port=os.getenv("POSTGRES_PORT", "5432"),
        dbname=os.getenv("POSTGRES_DB", "postgres"),
        user=os.getenv("POSTGRES_USER", "postgres"),
        password=os.getenv("POSTGRES_PASSWORD", ""),
        connect_timeout=5,
    )


def preparar_tabla(con):
    con.execute(
        """CREATE TABLE IF NOT EXISTS lecturas (
               id SERIAL PRIMARY KEY,
               temperatura REAL NOT NULL,
               humedad REAL NOT NULL,
               alerta BOOLEAN NOT NULL,
               creada TIMESTAMPTZ NOT NULL DEFAULT now()
           )"""
    )


@app.get("/salud")
def salud():
    """Prueba de humo: no toca la base de datos."""
    return {"estado": "ok", "version": APP_VERSION}


@app.post("/lecturas", status_code=201)
def crear_lectura(lectura: Lectura):
    alerta = hay_alerta(lectura.temperatura)
    try:
        with conectar() as con:
            preparar_tabla(con)
            con.execute(
                "INSERT INTO lecturas (temperatura, humedad, alerta) VALUES (%s, %s, %s)",
                (lectura.temperatura, lectura.humedad, alerta),
            )
    except psycopg.Error as e:
        raise HTTPException(status_code=503, detail=f"Base de datos no disponible: {e.__class__.__name__}")
    return {"temperatura": lectura.temperatura, "humedad": lectura.humedad, "alerta": alerta}


@app.get("/lecturas")
def listar_lecturas():
    try:
        with conectar() as con:
            preparar_tabla(con)
            filas = con.execute(
                "SELECT id, temperatura, humedad, alerta, creada FROM lecturas ORDER BY id DESC LIMIT 50"
            ).fetchall()
    except psycopg.Error as e:
        raise HTTPException(status_code=503, detail=f"Base de datos no disponible: {e.__class__.__name__}")
    return [
        {"id": f[0], "temperatura": f[1], "humedad": f[2], "alerta": f[3], "creada": f[4].isoformat()}
        for f in filas
    ]
