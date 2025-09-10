from database import obtener_conexion_db

def Consultar_Tareas(estado=None):
    conexion = obtener_conexion_db()
    if not conexion:
        return []
    
    cursor = conexion.cursor()
    
    if estado is None:
        cursor.execute("SELECT * FROM Tareas")
    else:
        estado_valor = 'Completada' if estado else 'Pendiente'
        cursor.execute("SELECT * FROM Tareas WHERE Estado = ?", estado_valor)
    
    tareas = cursor.fetchall()
    conexion.close()
    return tareas

def Agregar_Tarea(tarea):
    conexion = obtener_conexion_db()
    if not conexion:
        return None
    
    cursor = conexion.cursor()
    try:
        cursor.execute(
            "INSERT INTO Tareas (Titulo, Descripcion, Estado) VALUES (?, ?, ?)", 
            tarea.titulo, tarea.descripcion, 'Pendiente'
        )
        conexion.commit()
        tarea_id = cursor.lastrowid
        return tarea_id
    except Exception as e:
        print(f"Error al insertar tarea: {e}")
        conexion.rollback()
        return None
    finally:
        conexion.close()

def Actualizar_Tarea(tarea_id, tarea):
    conexion = obtener_conexion_db()
    if not conexion:
        return
    
    cursor = conexion.cursor()
    try:
        campos = []
        valores = []
        
        if tarea.titulo is not None:
            campos.append("Titulo = ?")
            valores.append(tarea.titulo)
        if tarea.descripcion is not None:
            campos.append("Descripcion = ?")
            valores.append(tarea.descripcion)
        if tarea.estado is not None:
            campos.append("Estado = ?")
            estado_valor = 'Completada' if tarea.estado else 'Pendiente'
            valores.append(estado_valor)
        
        if campos:
            consulta = f"UPDATE Tareas SET {', '.join(campos)} WHERE ID = ?"
            valores.append(tarea_id)
            cursor.execute(consulta, valores)
            conexion.commit()
    except Exception as e:
        print(f"Error al actualizar tarea: {e}")
        conexion.rollback()
    finally:
        conexion.close()

def Borrar_Tarea(tarea_id):
    conexion = obtener_conexion_db()
    if not conexion:
        return
    cursor = conexion.cursor()
    try:
        cursor.execute("DELETE FROM Tareas WHERE Id = ?", tarea_id)
        conexion.commit()
    except Exception as e:
        print(f"Error al eliminar tarea: {e}")
        conexion.rollback()
    finally:
        conexion.close()