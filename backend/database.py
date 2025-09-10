import pyodbc

def obtener_conexion_db():
    try:
        conexion = pyodbc.connect(
            'Driver={SQL Server};'
            'Server=localhost\\SQLEXPRESS;'
            'Database=PROYECTO TAREAS;'
            'Trusted_Connection=yes;'
        )
        return conexion
    except Exception as e:
        print("ERROR CON LA CONEXIÓN A LA BASE DE DATOS:", e)
        return None