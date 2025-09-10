from pydantic import BaseModel
from typing import Optional

class Creacion_tarea(BaseModel):
    titulo: str
    descripcion: str

class Actualizar_tarea(BaseModel):
    titulo: Optional[str] = None
    descripcion: Optional[str] = None
    estado: Optional[bool] = None

class Respuesta_tarea(BaseModel):
    id: int
    titulo: str
    descripcion: str
    estado: str