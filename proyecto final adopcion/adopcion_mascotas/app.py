# app.py
# Sistema de Adopción de Mascotas
# Laboratorio de Introducción a la Programación - Ingeniería en Software
from flask import Flask, render_template, request, redirect, url_for, session, flash

app = Flask(__name__)
app.secret_key = "laboratorio_programacion_2026"  # necesaria para usar session y flash

# ======================================================
# DATOS TEMPORALES (listas). Se borran al apagar el programa.
# ======================================================
USUARIO = "andre"
CONTRASENA = "1205"

mascotas = [
    {"id": 1, "nombre": "Firulais", "especie": "Perro", "edad": 3,
     "descripcion": "Juguetón y muy cariñoso.", "icono": "🐶",
     "adoptada": False, "adoptante": ""},
    {"id": 2, "nombre": "Misu", "especie": "Gato", "edad": 2,
     "descripcion": "Tranquilo, le encanta dormir al sol.", "icono": "🐱",
     "adoptada": False, "adoptante": ""},
    {"id": 3, "nombre": "Copito", "especie": "Conejo", "edad": 1,
     "descripcion": "Pequeño, curioso y muy suave.", "icono": "🐰",
     "adoptada": False, "adoptante": ""},
]
solicitudes = []


# ======================================================
# FUNCIONES AUXILIARES
# ======================================================
def sesion_iniciada():
    """Devuelve True (bool) si el usuario ya inició sesión."""
    activa = False
    if "usuario" in session:
        activa = True
    return activa


def elegir_icono(especie):
    """Elige un emoji según la especie."""
    especie = especie.lower()
    if especie == "perro":
        return "🐶"
    elif especie == "gato":
        return "🐱"
    elif especie == "conejo":
        return "🐰"
    elif especie == "ave":
        return "🐦"
    else:
        return "🐾"


def buscar_mascota(id_buscado):
    """Busca una mascota por su id. Devuelve None si no existe."""
    encontrada = None
    for m in mascotas:
        if m["id"] == id_buscado:
            encontrada = m
            break  # ya la encontramos, no seguimos buscando
    return encontrada


def generar_id():
    """Busca el primer número de id que no esté usado."""
    nuevo_id = 1
    while buscar_mascota(nuevo_id) is not None:
        nuevo_id += 1
    return nuevo_id


def validar_edad(texto):
    """Convierte la edad a número. Devuelve (edad, mensaje_de_error)."""
    try:
        edad = float(texto)
    except ValueError:
        return None, "La edad debe ser un número (por ejemplo 2 o 0.5)."

    if edad >= 0 and edad <= 30:
        if edad == int(edad):   # si es 3.0 lo guardamos como 3
            edad = int(edad)
        return edad, ""
    else:
        return None, "La edad debe estar entre 0 y 30 años."


def lista_de(adoptadas):
    """Devuelve las mascotas adoptadas (True) o las disponibles (False)."""
    resultado = []
    for m in mascotas:
        if m["adoptada"] == adoptadas:
            resultado.append(m)
    return resultado


def contar_disponibles():
    total = 0
    for m in mascotas:
        if m["adoptada"]:
            continue  # salta las adoptadas
        total += 1
    return total


def buscar_mascotas(texto):
    """Busca entre las disponibles por nombre o especie."""
    texto = texto.strip().lower()
    resultado = []
    for m in mascotas:
        if m["adoptada"]:
            continue
        if texto in m["nombre"].lower() or texto in m["especie"].lower():
            resultado.append(m)
    return resultado


def buscar_solicitante(id_mascota):
    """Regresa el nombre de la primera persona que pidió esa mascota."""
    for s in solicitudes:
        if s["id_mascota"] == id_mascota:
            return s["persona"]
    return "Sin solicitud registrada"


def marcar_adoptada(id_mascota):
    """Cambia el estado de disponible a adoptada. Devuelve True si se pudo."""
    for i in range(len(mascotas)):
        if mascotas[i]["id"] == id_mascota:
            if mascotas[i]["adoptada"]:
                return False  # ya estaba adoptada
            mascotas[i]["adoptada"] = True
            mascotas[i]["adoptante"] = buscar_solicitante(id_mascota)
            return True
    return False


def solicitud_repetida(id_mascota, persona):
    """True si esa persona ya pidió esa misma mascota."""
    repetida = False
    for s in solicitudes:
        if s["id_mascota"] != id_mascota:
            continue
        if s["persona"].lower() == persona.lower():
            repetida = True
            break
    return repetida


# ======================================================
# RUTAS (páginas)
# ======================================================
@app.route("/")
def inicio():
    if sesion_iniciada():
        return redirect(url_for("menu"))
    return redirect(url_for("login"))


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        usuario = request.form.get("usuario", "").strip()
        contrasena = request.form.get("contrasena", "")

        if usuario == "" or contrasena == "":
            flash("Escribe tu usuario y tu contraseña.", "error")
        elif usuario == USUARIO and contrasena == CONTRASENA:
            session["usuario"] = usuario
            return redirect(url_for("menu"))
        else:
            flash("Usuario o contraseña incorrectos.", "error")
    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    flash("Cerraste sesión correctamente.", "ok")
    return redirect(url_for("login"))


@app.route("/menu")
def menu():
    if not sesion_iniciada():
        return redirect(url_for("login"))
    return render_template("menu.html", disponibles=contar_disponibles())


@app.route("/registrar", methods=["GET", "POST"])
def registrar():
    if not sesion_iniciada():
        return redirect(url_for("login"))

    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        especie = request.form.get("especie", "").strip()
        edad_texto = request.form.get("edad", "").strip()
        descripcion = request.form.get("descripcion", "").strip()
        edad, error_edad = validar_edad(edad_texto)

        if nombre == "" or especie == "" or edad_texto == "" or descripcion == "":
            flash("Todos los campos son obligatorios.", "error")
        elif error_edad != "":
            flash(error_edad, "error")
        elif len(descripcion) > 120:
            flash("La descripción no puede pasar de 120 caracteres.", "error")
        else:
            mascota = {
                "id": generar_id(),
                "nombre": nombre.title(),
                "especie": especie.title(),
                "edad": edad,
                "descripcion": descripcion,
                "icono": elegir_icono(especie),
                "adoptada": False,
                "adoptante": "",
            }
            mascotas.append(mascota)
            flash("¡Mascota registrada correctamente!", "ok")
            return redirect(url_for("lista_disponibles"))
        return render_template("registrar.html", datos=request.form)
    return render_template("registrar.html", datos={})


@app.route("/mascotas")
def lista_disponibles():
    if not sesion_iniciada():
        return redirect(url_for("login"))
    texto = request.args.get("q", "").strip()
    resultado = buscar_mascotas(texto)
    return render_template("mascotas.html", mascotas=resultado, texto=texto,
                           total=contar_disponibles())


@app.route("/solicitud", methods=["GET", "POST"])
def solicitud():
    if not sesion_iniciada():
        return redirect(url_for("login"))

    if request.method == "POST":
        persona = request.form.get("persona", "").strip()
        try:
            id_mascota = int(request.form.get("id_mascota", ""))
        except ValueError:
            id_mascota = 0
        mascota = buscar_mascota(id_mascota)

        if mascota is None or mascota["adoptada"]:
            flash("Elige una mascota disponible.", "error")
        elif len(persona) < 3:
            flash("El nombre debe tener al menos 3 letras.", "error")
        elif not persona.replace(" ", "").isalpha():
            flash("El nombre solo puede tener letras y espacios.", "error")
        elif solicitud_repetida(id_mascota, persona):
            flash("Esa persona ya pidió a esta mascota.", "error")
        else:
            solicitudes.append({"id_mascota": id_mascota,
                                "mascota": mascota["nombre"],
                                "persona": persona.title()})
            flash("Solicitud registrada. ¡Gracias por querer adoptar!", "ok")
            return redirect(url_for("solicitud"))

    return render_template("solicitud.html", mascotas=lista_de(False),
                           solicitudes=solicitudes)


@app.route("/estado", methods=["GET", "POST"])
def estado():
    if not sesion_iniciada():
        return redirect(url_for("login"))

    if request.method == "POST":
        try:
            id_mascota = int(request.form.get("id_mascota", ""))
        except ValueError:
            id_mascota = 0

        if marcar_adoptada(id_mascota):
            flash("La mascota ahora aparece como adoptada. 🎉", "ok")
        else:
            flash("No se pudo cambiar el estado de esa mascota.", "error")
        return redirect(url_for("estado"))

    return render_template("estado.html", mascotas=lista_de(False))


@app.route("/adoptadas")
def adoptadas():
    if not sesion_iniciada():
        return redirect(url_for("login"))
    return render_template("adoptadas.html", mascotas=lista_de(True))


@app.route("/resumen")
def resumen():
    if not sesion_iniciada():
        return redirect(url_for("login"))
    disponibles = contar_disponibles()
    total = len(mascotas)
    if total > 0:
        porcentaje = round(disponibles / total * 100)  # float -> int
    else:
        porcentaje = 0
    return render_template("resumen.html", disponibles=disponibles,
                           adoptadas=total - disponibles, total=total,
                           solicitudes=len(solicitudes), porcentaje=porcentaje)


if __name__ == "__main__":
    app.run(debug=True)
