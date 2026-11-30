#--------------------------------------------------------------------------------
#2. ARCHIVO: app.py (Rutas y Controlador)
#--------------------------------------------------------------------------------
import practica2_crud_flask.db as db
from flask import Flask, render_template, request, redirect, abort

app = Flask(__name__)

# Ruta principal: Redirige a listar carreras
@app.route('/')
def inicio():
    return redirect('/carreras')


# ==========================================
# RUTAS DE CARRERAS
# ==========================================

# Listar Carreras
@app.route('/carreras', methods=['GET'])
def listar_carreras():
    carreras = db.obtener_carreras()
    return render_template('carreras/lista.html', carreras=carreras)


# Crear Carrera (Conservando lo escrito si hay error)
@app.route('/carreras/nueva', methods=['GET', 'POST'])
def crear_carrera():
    if request.method == 'POST':
        nombre = request.form.get('nombre')
        descripcion = request.form.get('descripcion')

        datos_ingresados = {'nombre': nombre, 'descripcion': descripcion}

        # Validaciones
        if not nombre or not nombre.strip():
            return render_template('carreras/form.html', error="El nombre de la carrera es obligatorio", carrera=datos_ingresados)

        exito = db.crear_carrera(nombre.strip(), descripcion.strip() if descripcion else '')
        if exito:
            return redirect('/carreras')
        else:
            # Si MySQL falla (ej. nombre duplicado), reenvía el diccionario para conservar lo tipeado
            return render_template('carreras/form.html', error="El nombre de la carrera ya existe", carrera=datos_ingresados)

    return render_template('carreras/form.html')


# Editar Carrera (Conservando lo escrito si falla)
@app.route('/carreras/<int:id>/editar', methods=['GET', 'POST'])
def editar_carrera(id):
    carrera = db.obtener_carrera_por_id(id)
    if not carrera:
        abort(404)

    if request.method == 'POST':
        nombre = request.form.get('nombre')
        descripcion = request.form.get('descripcion')

        datos_editados = {'id': id, 'nombre': nombre, 'descripcion': descripcion}

        if not nombre or not nombre.strip():
            return render_template('carreras/form.html', error="El nombre es obligatorio", carrera=datos_editados)

        exito = db.editar_carrera(id, nombre.strip(), descripcion.strip() if descripcion else '')
        if exito:
            return redirect('/carreras')
        else:
            return render_template('carreras/form.html', error="Error al actualizar la carrera (nombre duplicado o inválido)", carrera=datos_editados)

    return render_template('carreras/form.html', carrera=carrera)


# Eliminar Carrera (Con mensaje de alerta elegante en lista.html)
@app.route('/carreras/<int:id>/eliminar', methods=['POST'])
def eliminar_carrera(id):
    carrera = db.obtener_carrera_por_id(id)
    if not carrera:
        abort(404)

    exito = db.eliminar_carrera(id)
    if exito:
        return redirect('/carreras')
    else:
        # En lugar de texto plano, recarga la lista mostrando una alerta Bootstrap
        carreras = db.obtener_carreras()
        return render_template('carreras/lista.html', carreras=carreras, error="No se puede eliminar la carrera porque tiene estudiantes registrados.")
    
# Detalle de Carrera (Paso 4 - Punto 3)
@app.route('/carreras/<int:id>', methods=['GET'])
def detalle_carrera(id):
    carrera = db.obtener_carrera_por_id(id)
    if not carrera:
        abort(404)

    estudiantes = db.obtener_estudiantes_por_carrera(id)
    return render_template('carreras/detalle.html', carrera=carrera, estudiantes=estudiantes)


# ==========================================
# RUTAS DE ESTUDIANTES
# ==========================================

# Listar Estudiantes (Paso 4 - Punto 2: Buscador y Filtro Combinado)
@app.route('/estudiantes', methods=['GET'])
def listar_estudiantes():
    q = request.args.get('q', '').strip()
    carrera_id = request.args.get('carrera_id', '').strip()

    carrera_id = int(carrera_id) if carrera_id.isdigit() else None

    estudiantes = db.obtener_estudiantes(q=q, carrera_id=carrera_id)
    carreras = db.obtener_carreras()

    return render_template('estudiantes/lista.html', estudiantes=estudiantes, carreras=carreras, q=q, carrera_id_sel=carrera_id)

# Crear Estudiante
@app.route('/estudiantes/nuevo', methods=['GET', 'POST'])
def crear_estudiante():
    carreras = db.obtener_carreras()

    if request.method == 'POST':
        nombre = request.form.get('nombre')
        apellido = request.form.get('apellido')
        correo = request.form.get('correo')
        carrera_id = request.form.get('carrera_id')

        # Se guarda lo que el usuario escribió en un diccionario 'estudiante'
        datos_ingresados = {
            'nombre': nombre,
            'apellido': apellido,
            'correo': correo,
            'carrera_id': int(carrera_id) if carrera_id and carrera_id.isdigit() else None
        }

        # 1. Validar formato de correo en servidor
        if not correo or '@' not in correo:
            return render_template(
                'estudiantes/form.html',
                carreras=carreras,
                error="El formato del correo es inválido",
                estudiante=datos_ingresados
            )

        # 2. Intentar guardar en la Base de Datos
        exito = db.crear_estudiante(nombre, apellido, correo, int(carrera_id))
        if exito:
            return redirect('/estudiantes')
        else:
            # Si falla (por ejemplo, correo duplicado), se recarga el formulario
            # pasando 'estudiante=datos_ingresados' para que conserve lo escrito.
            return render_template(
                'estudiantes/form.html',
                carreras=carreras,
                error="El correo ya se encuentra registrado",
                estudiante=datos_ingresados
            )

    # Petición GET: Cargar el formulario vacío
    return render_template('estudiantes/form.html', carreras=carreras)
    
# Editar Estudiante
@app.route('/estudiantes/<int:id>/editar', methods=['GET', 'POST'])
def editar_estudiante(id):
    estudiante = db.obtener_estudiante_por_id(id)
    if not estudiante:
        abort(404)

    carreras = db.obtener_carreras()

    if request.method == 'POST':
        nombre = request.form.get('nombre')
        apellido = request.form.get('apellido')
        correo = request.form.get('correo')
        carrera_id = request.form.get('carrera_id')

        exito = db.editar_estudiante(id, nombre, apellido, correo, int(carrera_id))
        if exito:
            return redirect('/estudiantes')
        else:
            return render_template('estudiantes/form.html', estudiante=estudiante, carreras=carreras, error="Error al actualizar datos")

    return render_template('estudiantes/form.html', estudiante=estudiante, carreras=carreras)

# Eliminar Estudiante
@app.route('/estudiantes/<int:id>/eliminar', methods=['POST'])
def eliminar_estudiante(id):
    estudiante = db.obtener_estudiante_por_id(id)
    if not estudiante:
        abort(404)

    db.eliminar_estudiante(id)
    return redirect('/estudiantes')


# ==========================================
# MANEJADOR DE ERROR 404 (Paso 4 - Punto 4)
# ==========================================
@app.errorhandler(404)
def pagina_no_encontrada(e):
    return render_template('404.html'), 404


if __name__ == '__main__':
    app.run(debug=True)
