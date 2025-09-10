from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from schema import Creacion_tarea, Actualizar_tarea, Respuesta_tarea
import crud
import os

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

current_dir = os.path.dirname(os.path.abspath(__file__))
frontend_path = os.path.join(current_dir, '..', 'frontend')

if not os.path.exists(frontend_path):
    os.makedirs(frontend_path)

app.mount("/static", StaticFiles(directory=frontend_path), name="static")

@app.get("/")
async def read_index():
    index_file = os.path.join(frontend_path, 'index.html')
    if os.path.exists(index_file):
        return FileResponse(index_file)
    else:
        return {"error": "Archivo index.html no encontrado"}

@app.get("/index.html")
async def read_index_html():
    index_file = os.path.join(frontend_path, 'index.html')
    if os.path.exists(index_file):
        return FileResponse(index_file)
    else:
        return {"error": "Archivo index.html no encontrado"}

@app.get("/tareas")
def Ver_Tareas():
    tareas = crud.Consultar_Tareas()
    return [{
        "id": tarea[0], 
        "titulo": tarea[1], 
        "descripcion": tarea[2], 
        "estado": tarea[3]
    } for tarea in tareas]

@app.post("/tareas", response_model=dict)
def Crear_Tarea(tarea: Creacion_tarea):
    tarea_id = crud.Agregar_Tarea(tarea)
    return {"id": tarea_id, **tarea.dict(), "estado": "Pendiente"}

@app.put("/tareas/{tarea_id}")
def Actualizar_Tarea(tarea_id: int, tarea: Actualizar_tarea):
    crud.Actualizar_Tarea(tarea_id, tarea)
    return {"mensaje": "Tarea actualizada"}

@app.delete("/tareas/{tarea_id}")
def Eliminar_Tarea(tarea_id: int):
    crud.Borrar_Tarea(tarea_id)
    return {"mensaje": "Tarea eliminada"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)