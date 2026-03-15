from fastapi import FastAPI, HTTPException, Query
from typing import List, Optional
from datetime import date, timedelta
from app.schemas import Producto, ProductoCreate

app = FastAPI(
    title="API REST Inventario de Productos (En Memoria)",
    description="API REST para gestión de inventario de productos, incluyendo fecha de caducidad. Los datos se almacenan en memoria y se reinician con cada ejecución.",
    version="1.0.0"
)

# Almacenamiento en memoria para los productos
productos_db: List[Producto] = []
next_id = 1

@app.post("/productos/", response_model=Producto, status_code=201)
async def create_producto(producto: ProductoCreate):
    global next_id
    db_producto = Producto(id=next_id, **producto.model_dump())
    productos_db.append(db_producto)
    next_id += 1
    return db_producto

@app.get("/productos/", response_model=List[Producto])
async def read_productos(
    skip: int = 0,
    limit: int = 100,
    caducados: Optional[bool] = None,
    proximos_a_caducar_dias: Optional[int] = None
):
    current_date = date.today()
    filtered_productos = productos_db

    if caducados is not None:
        if caducados:
            filtered_productos = [p for p in filtered_productos if p.fecha_caducidad < current_date]
        else:
            filtered_productos = [p for p in filtered_productos if p.fecha_caducidad >= current_date]

    if proximos_a_caducar_dias is not None:
        fecha_limite = current_date + timedelta(days=proximos_a_caducar_dias)
        filtered_productos = [
            p for p in filtered_productos
            if current_date <= p.fecha_caducidad <= fecha_limite
        ]

    return filtered_productos[skip : skip + limit]

@app.get("/productos/{producto_id}", response_model=Producto)
async def read_producto(producto_id: int):
    for producto in productos_db:
        if producto.id == producto_id:
            return producto
    raise HTTPException(status_code=404, detail="Producto no encontrado")

@app.put("/productos/{producto_id}", response_model=Producto)
async def update_producto(producto_id: int, producto: ProductoCreate):
    for index, p in enumerate(productos_db):
        if p.id == producto_id:
            updated_producto = Producto(id=producto_id, **producto.model_dump())
            productos_db[index] = updated_producto
            return updated_producto
    raise HTTPException(status_code=404, detail="Producto no encontrado")

@app.delete("/productos/{producto_id}", status_code=204)
async def delete_producto(producto_id: int):
    global productos_db
    initial_len = len(productos_db)
    productos_db = [p for p in productos_db if p.id != producto_id]
    if len(productos_db) == initial_len:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return
