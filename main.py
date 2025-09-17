from fastapi import FastAPI, File, UploadFile, HTTPException,Query
from fastapi.responses import JSONResponse
from etl.process_csv import etl_process
from config.db import engine, Base
from model.user_connection import UserConnection 
from schema.paginate_sales_schema import PaginatedSales
from schema.sales_schema import VentasSchema
from typing import List, Optional

app = FastAPI(
    title="API ETL",
    description="Este proyecto combina el proceso de ETL y el almacenamiento en postgres para una inserción más rapida y limpia de los datos." \
    "Tecnologias usadas: Python, Postgres, sqlalchemy + psycopg, pandas",
    version="1.0.0",
    contact={
        "name": "César Álvarez",
        "email": "cealalvarezr@gmail.com",
    },
)
conn = UserConnection()



Base.metadata.create_all(bind=engine) 
print("Se crearon las tablas")

@app.get("/")
def init_route():
    """
    Te informa si la conexión con la API está bien.
    """
    conn
    return {"status": "Ok"}

@app.post("/api/etl")
async def etl(file: UploadFile = File(...)):
    """
    Retorna el nombre de las columnas insertadas en la base de datos.
    """
    if file.content_type != "text/csv":
        raise HTTPException(
            status_code=400,
            detail=f"Tipo de archivo no soportado: {file.content_type}. Solo se permite 'csv'"
        )
    
    try:
        content = await file.read()
        result = etl_process(content)

        return {
            "filename": file.filename,
            "status": "success",
            "data": result
        }

    except UnicodeDecodeError:
        raise HTTPException(
            status_code=400,
            detail="Error al decodificar el archivo. Asegúrate de que esté en formato UTF-8."
        )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Ocurrió un error al procesar el CSV: {str(e)}"
        )
    
@app.get("/api/all", response_model=PaginatedSales)
def get_all(
    skip: int = Query(0, ge=0, description="Número de registros a omitir"),
    limit: int = Query(100, le=1000, description="Cantidad máxima de registros a devolver")
    ):
    """
    Retorna todos los registros de forma paginada para una consulta más rapida.
    """
    try:
         sales = conn.get_paginated(skip=skip, limit=limit)
         return {
            "status": 200,
            "skip": skip,
            "limit": limit,
            "sales": sales
        }
    except Exception as e:
        return {"status": 500, "skip": skip, "limit": limit, "sales": [], "detail": str(e)}
    
@app.delete("/api/delete-all")
def resetdb():
    """
    Elimina todos los registros de la tabla (Reset Table).
    """
    try:
        return {
            "status": 204,
            "detail": conn.delete_all()
        }
    except Exception as e:
        return {
            "status": 500,
            "detail": str(e)
        }

@app.get("/api/get-by-date", response_model=List[VentasSchema])
def get_by_date(
    year: Optional[int] = Query(None, ge=1900, le=2100, description="Año a filtrar"),
    month: Optional[int] = Query(None, ge=1, le=12, description="Mes a filtrar"),
    day: Optional[int] = Query(None, ge=1, le=31, description="Día a filtrar")
):
    """
    Retorna los registros que coincidan con los valores ingresados.
    """
    try:
        sales = conn.get_by_date(year=year, month=month, day=day)
        return sales
    except Exception as e:
        return {
            "status": 500,
            "detail": str(e)
        }
    
@app.get("/api/worst-sale")
def get_worst_sale():
    """
    Retorna el registro con la peor ganancia obtenida.
    """
    try:
        return {
            "status":200,
            "sale": conn.negative_profit()
        }
    except Exception as e:
        return {
            "status": 500,
            "detail": str(e)
        }
    
@app.get("/api/best_sale")
def get_best_sale():
    """
    Retorna el registro con la mejor ganancia obtenida.
    """
    try:
        return {
            "status":200,
            "sale": conn.positive_profit()
        }
    except Exception as e:
        return {
            "status": 500,
            "detail": str(e)
        }