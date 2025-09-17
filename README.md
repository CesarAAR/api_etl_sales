# ETL Sales API

API construida con **FastAPI** para procesar archivos CSV de ventas, limpiar los datos, almacenarlos en **PostgreSQL** y consultar la información de manera eficiente con **paginación** y filtros por fecha.

---

## 🛠 Tecnologías usadas

- Python 3.11+  
- FastAPI  
- SQLAlchemy ORM  
- Pydantic  
- PostgreSQL  
- Pandas (para procesamiento ETL de CSVs)  

---

## 🚀 Instalación y setup

1. **Clonar repositorio**

```bash
git clone https://github.com/tu_usuario/etl-sales-api.git
cd etl-sales-api
```

2. **Crear entorno virtual**

```bash
python -m venv venv
source venv/bin/activate  # Linux / Mac
venv\Scripts\activate     # Windows
```

3. **Instalar dependencias**

```bash
pip install -r requirements.txt
```

4. **Configurar base de datos**

Crea una base de datos en PostgreSQL, por ejemplo etl_sales.
Configura la conexión en config/db.py:

```python
DATABASE_URL = "postgresql+psycopg://usuario:password@127.0.0.1:5432/etl_sales"
```

## ⚙️ Estructura del proyecto

```graphql
gastapi_etl/
│
├── config/
│   └── db.py                # Configuración SQLAlchemy
├── etl/
│   └── process_csv.py       # Procesamiento ETL de CSV
├── models/
│   └── models.py            # Definición de tablas SQLAlchemy
│   └── user_connection.py   # Operaciones CRUD con la base de datos
├── schemas/
│   └── sales_schema.py              # Schemas Pydantic
│   └── date_schema.py               # Schemas Pydantic
│   └── paginate_sales_schema.py     # Schemas Pydantic
│   └── range_dates_schema.py        # Schemas Pydantic
├── main.py                          # Entrypoint de FastAPI
├── requirements.txt
├── SampleSuperstore.csv             # Documento csv de prueba (decode UTF-8)
└── README.md
```

## 📝 Endpoints

1. **Ping de prueba**

```http
GET /
```
**Respuesta**
```json
{"status": "ok"}
```

```

```
2. **Subir CSV y procesar ETL**

```http
POST /api/etl
```
***Body: archivo CSV (multipart/form-data)***

**Respuesta**
```json
{
  "num_records": 1000,
  "columns": ["order_id", "order_date", "ship_date", "product_id", "product_name", "sales", "quantity", "discount", "profit"]
}
```

**3. Obtener todas las ventas (paginación)**

```http
GET /api/all?skip=0&limit=100
```

***Query parameters:***

***skip: registros a omitir (default=0)***

***limit: máximo de registros a devolver (default=100)***

**Respuesta:**

```json
{
  "status": 200,
  "skip": 0,
  "limit": 100,
  "sales": [
    {
      "id": 1,
      "order_id": "CA-2016-152156",
      "order_date": "2016-11-08",
      "ship_date": "2016-11-11",
      "product_id": "FUR-BO-10001798",
      "product_name": "Bush Somerset Collection Bookcase",
      "sales": 261.96,
      "quantity": 2,
      "discount": 0,
      "profit": 41.91
    }
  ]
}
```

**4. Filtrar por fecha**

```http
GET /api/get-by-date?year=2015&month=4&day=26
```

*** Query parameters: year (opcional) month (opcional) day (opcional) ***

**Respuesta: similar a /api/all, devuelve solo las ventas que coinciden con la fecha.**

5. **Obtener la venta con menor ganancia**

```http
GET /api/worst_sale
```

**Respuesta:**

```json
{
  "id": 123,
  "order_id": "US-2015-108966",
  "order_date": "2015-10-11",
  "ship_date": "2015-10-18",
  "product_id": "FUR-TA-10000577",
  "product_name": "Bretford CR4500 Series Slim Rectangular Table",
  "sales": 957.57,
  "quantity": 5,
  "discount": 0.45,
  "profit": -383.03
}
```

6. **Obtener la venta con mayor ganancia**

```http
GET /api/best_sale
```

**Respuesta:**

```json
{
  "id": 123,
  "order_id": "US-2015-108966",
  "order_date": "2015-10-11",
  "ship_date": "2015-10-18",
  "product_id": "FUR-TA-10000577",
  "product_name": "Bretford CR4500 Series Slim Rectangular Table",
  "sales": 957.57,
  "quantity": 5,
  "discount": 0.45,
  "profit": -383.03
}
```

## 🏃‍♂️ Correr la API

```bash
uvicorn main:app --reload
```
Swagger UI: http://127.0.0.1:8000/docs