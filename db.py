import mysql.connector

def obtener_conexion():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",          # Sin contraseña según el enunciado
        database="academico"  # Base de datos academico
    )

# 1. Obtener todas las carreras con CONTEO de estudiantes (Paso 4 - Punto 1)
def obtener_carreras():
    conexion = None
    try:
        conexion = obtener_conexion()
        cursor = conexion.cursor(dictionary=True)
        sql = """
            SELECT c.id, c.nombre, c.descripcion, COUNT(e.id) AS total_estudiantes
            FROM carreras c
            LEFT JOIN estudiantes e ON c.id = e.carrera_id
            GROUP BY c.id, c.nombre, c.descripcion
            ORDER BY c.id DESC
        """
        cursor.execute(sql)
        resultados = cursor.fetchall()
        cursor.close()
        return resultados
    except Exception as e:
        print(f"Error al consultar carreras: {e}")
        return []
    finally:
        if conexion and conexion.is_connected():
            conexion.close()

# 2. Obtener una carrera por su ID
def obtener_carrera_por_id(id):
    conexion = None
    try:
        conexion = obtener_conexion()
        cursor = conexion.cursor(dictionary=True)
        sql = "SELECT * FROM carreras WHERE id = %s"
        cursor.execute(sql, (id,))
        carrera = cursor.fetchone()
        cursor.close()
        return carrera
    except Exception as e:
        print(f"Error al obtener carrera: {e}")
        return None
    finally:
        if conexion and conexion.is_connected():
            conexion.close()

# 3. Crear carrera
def crear_carrera(nombre, descripcion):
    conexion = None
    try:
        conexion = obtener_conexion()
        cursor = conexion.cursor()
        sql = "INSERT INTO carreras (nombre, descripcion) VALUES (%s, %s)"
        cursor.execute(sql, (nombre, descripcion))
        conexion.commit()
        cursor.close()
        return True
    except Exception as e:
        print(f"Error al insertar carrera: {e}")
        if conexion:
            conexion.rollback()
        return False
    finally:
        if conexion and conexion.is_connected():
            conexion.close()

# 4. Editar carrera
def editar_carrera(id, nombre, descripcion):
    conexion = None
    try:
        conexion = obtener_conexion()
        cursor = conexion.cursor()
        sql = "UPDATE carreras SET nombre = %s, descripcion = %s WHERE id = %s"
        cursor.execute(sql, (nombre, descripcion, id))
        conexion.commit()
        cursor.close()
        return True
    except Exception as e:
        print(f"Error al actualizar carrera: {e}")
        if conexion:
            conexion.rollback()
        return False
    finally:
        if conexion and conexion.is_connected():
            conexion.close()

# 5. Eliminar carrera
def eliminar_carrera(id):
    conexion = None
    try:
        conexion = obtener_conexion()
        cursor = conexion.cursor()
        sql = "DELETE FROM carreras WHERE id = %s"
        cursor.execute(sql, (id,))
        conexion.commit()
        cursor.close()
        return True
    except Exception as e:
        print(f"Error al eliminar carrera: {e}")
        if conexion:
            conexion.rollback()
        return False
    finally:
        if conexion and conexion.is_connected():
            conexion.close()

# 6. Obtener estudiantes pertenecientes a una carrera (Paso 4 - Punto 3: Detalle)
def obtener_estudiantes_por_carrera(carrera_id):
    conexion = None
    try:
        conexion = obtener_conexion()
        cursor = conexion.cursor(dictionary=True)
        sql = "SELECT * FROM estudiantes WHERE carrera_id = %s ORDER BY id DESC"
        cursor.execute(sql, (carrera_id,))
        estudiantes = cursor.fetchall()
        cursor.close()
        return estudiantes
    except Exception as e:
        print(f"Error al obtener estudiantes de la carrera: {e}")
        return []
    finally:
        if conexion and conexion.is_connected():
            conexion.close()


# ==========================================
# MÓDULO DE ESTUDIANTES
# ==========================================

# 1. Obtener estudiantes con BUSCADOR Y FILTRO COMBINADO (Paso 4 - Punto 2)
def obtener_estudiantes(q=None, carrera_id=None):
    conexion = None
    try:
        conexion = obtener_conexion()
        cursor = conexion.cursor(dictionary=True)
        sql = """
            SELECT e.id, e.nombre, e.apellido, e.correo, e.carrera_id, c.nombre AS carrera
            FROM estudiantes e
            INNER JOIN carreras c ON e.carrera_id = c.id
            WHERE 1=1
        """
        params = []

        # Búsqueda por apellido o correo
        if q:
            sql += " AND (e.apellido LIKE %s OR e.correo LIKE %s)"
            params.extend([f"%{q}%", f"%{q}%"])

        # Filtro por carrera
        if carrera_id:
            sql += " AND e.carrera_id = %s"
            params.append(carrera_id)

        sql += " ORDER BY e.id DESC"
        cursor.execute(sql, tuple(params))
        resultados = cursor.fetchall()
        cursor.close()
        return resultados
    except Exception as e:
        print(f"Error al consultar estudiantes: {e}")
        return []
    finally:
        if conexion and conexion.is_connected():
            conexion.close()

# 2. Obtener un estudiante por ID
def obtener_estudiante_por_id(id):
    conexion = None
    try:
        conexion = obtener_conexion()
        cursor = conexion.cursor(dictionary=True)
        sql = "SELECT * FROM estudiantes WHERE id = %s"
        cursor.execute(sql, (id,))
        estudiante = cursor.fetchone()
        cursor.close()
        return estudiante
    except Exception as e:
        print(f"Error al obtener estudiante: {e}")
        return None
    finally:
        if conexion and conexion.is_connected():
            conexion.close()

# 3. Crear estudiante (incluye apellido)
def crear_estudiante(nombre, apellido, correo, carrera_id):
    conexion = None
    try:
        conexion = obtener_conexion()
        cursor = conexion.cursor()
        sql = "INSERT INTO estudiantes (nombre, apellido, correo, carrera_id) VALUES (%s, %s, %s, %s)"
        cursor.execute(sql, (nombre, apellido, correo, carrera_id))
        conexion.commit()
        cursor.close()
        return True
    except Exception as e:
        print(f"Error al registrar estudiante: {e}")
        if conexion:
            conexion.rollback()
        return False
    finally:
        if conexion and conexion.is_connected():
            conexion.close()

# 4. Editar estudiante (incluye apellido)
def editar_estudiante(id, nombre, apellido, correo, carrera_id):
    conexion = None
    try:
        conexion = obtener_conexion()
        cursor = conexion.cursor()
        sql = "UPDATE estudiantes SET nombre = %s, apellido = %s, correo = %s, carrera_id = %s WHERE id = %s"
        cursor.execute(sql, (nombre, apellido, correo, carrera_id, id))
        conexion.commit()
        cursor.close()
        return True
    except Exception as e:
        print(f"Error al actualizar estudiante: {e}")
        if conexion:
            conexion.rollback()
        return False
    finally:
        if conexion and conexion.is_connected():
            conexion.close()

# 5. Eliminar estudiante
def eliminar_estudiante(id):
    conexion = None
    try:
        conexion = obtener_conexion()
        cursor = conexion.cursor()
        sql = "DELETE FROM estudiantes WHERE id = %s"
        cursor.execute(sql, (id,))
        conexion.commit()
        cursor.close()
        return True
    except Exception as e:
        print(f"Error al eliminar estudiante: {e}")
        if conexion:
            conexion.rollback()
        return False
    finally:
        if conexion and conexion.is_connected():
            conexion.close()
