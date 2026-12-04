# Sistema de Adopción de Mascotas
**Laboratorio de Introducción a la Programación · Ingeniería en Software (1.er semestre)**
Tecnologías: Python, Flask, HTML, CSS y un archivo pequeño de JavaScript.

---

## 1. Descripción general y objetivo

**Descripción.** Aplicación web sencilla para un refugio de animales. Una persona administradora inicia sesión, registra mascotas, consulta cuáles están disponibles, las busca por nombre o especie, registra las solicitudes de adopción, cambia una mascota a "adoptada" y consulta cuántas siguen disponibles.

**Objetivo.** Aplicar en un proyecto real los temas del semestre (condicionales, ciclos, tipos de datos, funciones y manejo de errores) construyendo un sistema web básico sin bases de datos ni programación orientada a objetos.

**Decisiones de diseño (fáciles de explicar):**
- Los datos viven en dos listas de Python (`mascotas` y `solicitudes`). Cada elemento es un diccionario. Al apagar el programa se borran. El sistema trae 3 mascotas de ejemplo para poder probarlo.
- Usuario de prueba: `admin` / contraseña `1234`.
- JavaScript solo se usa para mejoras de comodidad (mostrar contraseña, contador de caracteres, confirmación, ocultar mensajes). **Python siempre vuelve a validar todo** en el servidor.

---

## 2. Estructura de carpetas y archivos

```
adopcion_mascotas/
├── app.py                  ← Todo el código Python (lógica y rutas)
├── DOCUMENTACION.md        ← Este documento
├── templates/              ← Páginas HTML (Flask las busca aquí)
│   ├── base.html           ← Estructura común: barra superior y mensajes
│   ├── login.html          ← Inicio de sesión
│   ├── menu.html           ← Menú principal
│   ├── registrar.html      ← Registrar mascota
│   ├── mascotas.html       ← Lista de disponibles + búsqueda
│   ├── solicitud.html      ← Solicitudes de adopción
│   ├── estado.html         ← Marcar mascota como adoptada
│   ├── adoptadas.html      ← Mascotas adoptadas
│   └── resumen.html        ← Cuántas siguen disponibles
└── static/                 ← Archivos fijos (Flask los busca aquí)
    ├── css/estilos.css     ← Diseño
    └── js/script.js        ← Pequeñas mejoras de uso
```

**Cómo ejecutarlo:**
1. Instalar Flask: `pip install flask`
2. Abrir una terminal dentro de la carpeta `adopcion_mascotas`
3. Ejecutar: `python app.py`
4. Abrir en el navegador: `http://127.0.0.1:5000`

---

## 3. Código completo

### `app.py`

```python
# app.py
# Sistema de Adopción de Mascotas
# Laboratorio de Introducción a la Programación - Ingeniería en Software
from flask import Flask, render_template, request, redirect, url_for, session, flash

app = Flask(__name__)
app.secret_key = "laboratorio_programacion_2026"  # necesaria para usar session y flash

# ======================================================
# DATOS TEMPORALES (listas). Se borran al apagar el programa.
# ======================================================
USUARIO = "admin"
CONTRASENA = "1234"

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
```

### `templates/base.html`

```html
<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{% block titulo %}Adopción de Mascotas{% endblock %}</title>
  <link rel="stylesheet" href="{{ url_for('static', filename='css/estilos.css') }}">
</head>
<body>
  {% if session.get('usuario') %}
  <header class="barra">
    <a class="logo" href="{{ url_for('menu') }}">🐾 Adopta un amigo</a>
    <nav>
      <a href="{{ url_for('menu') }}">Menú</a>
      <a href="{{ url_for('lista_disponibles') }}">Disponibles</a>
      <a href="{{ url_for('adoptadas') }}">Adoptadas</a>
      <a class="salir" href="{{ url_for('logout') }}">Cerrar sesión</a>
    </nav>
  </header>
  {% endif %}

  <main class="contenedor">
    {% with mensajes = get_flashed_messages(with_categories=true) %}
      {% for categoria, texto in mensajes %}
        <div class="mensaje {{ categoria }}">{{ texto }}</div>
      {% endfor %}
    {% endwith %}

    {% block contenido %}{% endblock %}
  </main>

  <script src="{{ url_for('static', filename='js/script.js') }}"></script>
</body>
</html>
```

### `templates/login.html`

```html
{% extends "base.html" %}
{% block titulo %}Iniciar sesión{% endblock %}
{% block contenido %}
<section class="tarjeta login">
  <div class="emoji-grande">🐶🐱🐰</div>
  <h1>Sistema de Adopción de Mascotas</h1>
  <p class="subtitulo">Inicia sesión para continuar</p>

  <form method="post">
    <label for="usuario">Usuario</label>
    <input type="text" id="usuario" name="usuario" placeholder="admin" autofocus>

    <label for="contrasena">Contraseña</label>
    <div class="fila">
      <input type="password" id="contrasena" name="contrasena" placeholder="••••">
      <button type="button" id="ver-contrasena" class="boton secundario">Mostrar</button>
    </div>

    <button type="submit" class="boton">Entrar</button>
  </form>
  <p class="ayuda">Datos de prueba: usuario <b>admin</b> · contraseña <b>1234</b></p>
</section>
{% endblock %}
```

### `templates/menu.html`

```html
{% extends "base.html" %}
{% block titulo %}Menú principal{% endblock %}
{% block contenido %}
<h1>Menú principal</h1>
<p class="subtitulo">Hay <b>{{ disponibles }}</b> mascota(s) esperando un hogar.</p>

<div class="menu">
  <a class="opcion" href="{{ url_for('registrar') }}"><span>➕</span>Registrar mascota</a>
  <a class="opcion" href="{{ url_for('lista_disponibles') }}"><span>📋</span>Ver y buscar disponibles</a>
  <a class="opcion" href="{{ url_for('solicitud') }}"><span>📝</span>Solicitud de adopción</a>
  <a class="opcion" href="{{ url_for('estado') }}"><span>✅</span>Marcar como adoptada</a>
  <a class="opcion" href="{{ url_for('adoptadas') }}"><span>🏠</span>Mascotas adoptadas</a>
  <a class="opcion" href="{{ url_for('resumen') }}"><span>🔢</span>¿Cuántas quedan?</a>
  <a class="opcion salir" href="{{ url_for('logout') }}"><span>🚪</span>Cerrar sesión</a>
</div>
{% endblock %}
```

### `templates/registrar.html`

```html
{% extends "base.html" %}
{% block titulo %}Registrar mascota{% endblock %}
{% block contenido %}
<h1>Registrar mascota</h1>
<section class="tarjeta">
  <form method="post">
    <label for="nombre">Nombre</label>
    <input type="text" id="nombre" name="nombre" value="{{ datos.get('nombre', '') }}" placeholder="Ej. Luna">

    <label for="especie">Especie</label>
    <input type="text" id="especie" name="especie" value="{{ datos.get('especie', '') }}" placeholder="Perro, Gato, Conejo, Ave...">

    <label for="edad">Edad (en años)</label>
    <input type="text" id="edad" name="edad" value="{{ datos.get('edad', '') }}" placeholder="Ej. 2 o 0.5">

    <label for="descripcion">Descripción</label>
    <textarea id="descripcion" name="descripcion" rows="3" maxlength="120" placeholder="Cuéntanos cómo es su carácter">{{ datos.get('descripcion', '') }}</textarea>
    <p class="ayuda"><span id="contador">0</span> / 120 caracteres</p>

    <button type="submit" class="boton">Guardar mascota</button>
  </form>
</section>
{% endblock %}
```

### `templates/mascotas.html`

```html
{% extends "base.html" %}
{% block titulo %}Mascotas disponibles{% endblock %}
{% block contenido %}
<h1>Mascotas disponibles</h1>

<form method="get" class="busqueda">
  <input type="text" name="q" value="{{ texto }}" placeholder="Buscar por nombre o especie...">
  <button type="submit" class="boton">Buscar</button>
  {% if texto %}<a class="boton secundario" href="{{ url_for('lista_disponibles') }}">Ver todas</a>{% endif %}
</form>

{% if texto %}
  <p class="subtitulo">{{ mascotas|length }} resultado(s) para "{{ texto }}"</p>
{% else %}
  <p class="subtitulo">{{ total }} mascota(s) disponible(s)</p>
{% endif %}

<div class="cuadricula">
  {% for m in mascotas %}
  <article class="tarjeta mascota">
    <div class="icono">{{ m.icono }}</div>
    <h2>{{ m.nombre }}</h2>
    <p class="etiqueta">{{ m.especie }} · {{ m.edad }} año(s)</p>
    <p>{{ m.descripcion }}</p>
    <span class="estado disponible">Disponible</span>
  </article>
  {% else %}
  <p class="vacio">No se encontraron mascotas disponibles. 😿</p>
  {% endfor %}
</div>
{% endblock %}
```

### `templates/solicitud.html`

```html
{% extends "base.html" %}
{% block titulo %}Solicitud de adopción{% endblock %}
{% block contenido %}
<h1>Solicitud de adopción</h1>

<section class="tarjeta">
  {% if mascotas %}
  <form method="post">
    <label for="id_mascota">Mascota que quiere adoptar</label>
    <select id="id_mascota" name="id_mascota">
      {% for m in mascotas %}
      <option value="{{ m.id }}">{{ m.icono }} {{ m.nombre }} ({{ m.especie }})</option>
      {% endfor %}
    </select>

    <label for="persona">Nombre de la persona interesada</label>
    <input type="text" id="persona" name="persona" placeholder="Ej. Ana López">

    <button type="submit" class="boton">Registrar solicitud</button>
  </form>
  {% else %}
  <p class="vacio">No hay mascotas disponibles para solicitar.</p>
  {% endif %}
</section>

<h2>Solicitudes registradas</h2>
{% if solicitudes %}
<table>
  <tr><th>#</th><th>Persona</th><th>Mascota</th></tr>
  {% for s in solicitudes %}
  <tr><td>{{ loop.index }}</td><td>{{ s.persona }}</td><td>{{ s.mascota }}</td></tr>
  {% endfor %}
</table>
{% else %}
<p class="vacio">Todavía no hay solicitudes.</p>
{% endif %}
{% endblock %}
```

### `templates/estado.html`

```html
{% extends "base.html" %}
{% block titulo %}Marcar como adoptada{% endblock %}
{% block contenido %}
<h1>Marcar mascota como adoptada</h1>

<section class="tarjeta">
  {% if mascotas %}
  <form method="post" id="form-estado">
    <label for="id_mascota">Mascota</label>
    <select id="id_mascota" name="id_mascota">
      {% for m in mascotas %}
      <option value="{{ m.id }}">{{ m.icono }} {{ m.nombre }} ({{ m.especie }})</option>
      {% endfor %}
    </select>
    <button type="submit" class="boton">Cambiar a adoptada</button>
  </form>
  <p class="ayuda">Si la mascota tiene una solicitud registrada, se guarda como su adoptante.</p>
  {% else %}
  <p class="vacio">No quedan mascotas disponibles. 🎉</p>
  {% endif %}
</section>
{% endblock %}
```

### `templates/adoptadas.html`

```html
{% extends "base.html" %}
{% block titulo %}Mascotas adoptadas{% endblock %}
{% block contenido %}
<h1>Mascotas adoptadas</h1>
<p class="subtitulo">{{ mascotas|length }} mascota(s) ya tienen hogar.</p>

<div class="cuadricula">
  {% for m in mascotas %}
  <article class="tarjeta mascota">
    <div class="icono">{{ m.icono }}</div>
    <h2>{{ m.nombre }}</h2>
    <p class="etiqueta">{{ m.especie }} · {{ m.edad }} año(s)</p>
    <p>Adoptante: <b>{{ m.adoptante }}</b></p>
    <span class="estado adoptada">Adoptada</span>
  </article>
  {% else %}
  <p class="vacio">Todavía no hay mascotas adoptadas.</p>
  {% endfor %}
</div>
{% endblock %}
```

### `templates/resumen.html`

```html
{% extends "base.html" %}
{% block titulo %}Resumen{% endblock %}
{% block contenido %}
<h1>¿Cuántas mascotas siguen disponibles?</h1>

<div class="cifras">
  <div class="tarjeta cifra"><strong>{{ disponibles }}</strong>Disponibles</div>
  <div class="tarjeta cifra"><strong>{{ adoptadas }}</strong>Adoptadas</div>
  <div class="tarjeta cifra"><strong>{{ solicitudes }}</strong>Solicitudes</div>
</div>

<section class="tarjeta">
  <p>{{ porcentaje }}% de las {{ total }} mascotas registradas siguen disponibles.</p>
  <div class="barra-progreso"><div style="width: {{ porcentaje }}%"></div></div>
</section>
{% endblock %}
```

### `static/css/estilos.css`

```css
/* estilos.css - Diseño del Sistema de Adopción de Mascotas */
:root {
  --coral: #ff7a59;
  --coral-oscuro: #e8613f;
  --verde: #2a9d8f;
  --oscuro: #264653;
  --fondo: #fff7ef;
  --blanco: #ffffff;
  --gris: #6b7a80;
}

* { box-sizing: border-box; }

body {
  margin: 0;
  font-family: "Segoe UI", Arial, sans-serif;
  background: var(--fondo);
  color: var(--oscuro);
  line-height: 1.5;
}

h1 { margin: 0 0 6px; font-size: 1.9rem; }
h2 { margin: 0 0 6px; font-size: 1.2rem; }
a { color: inherit; text-decoration: none; }

/* ---------- Barra superior ---------- */
.barra {
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 10px;
  background: var(--oscuro);
  color: var(--blanco);
  padding: 14px 28px;
}
.logo { font-size: 1.25rem; font-weight: 700; }
.barra nav a { margin-left: 18px; opacity: 0.85; }
.barra nav a:hover { opacity: 1; }
.barra nav a.salir { color: #ffb4a2; }

.contenedor { max-width: 960px; margin: 0 auto; padding: 28px 20px 50px; }
.subtitulo { color: var(--gris); margin: 0 0 22px; }

/* ---------- Tarjetas ---------- */
.tarjeta {
  background: var(--blanco);
  border-radius: 16px;
  padding: 24px;
  box-shadow: 0 4px 16px rgba(38, 70, 83, 0.1);
  margin-bottom: 22px;
}

/* ---------- Formularios ---------- */
label { display: block; font-weight: 600; margin: 14px 0 6px; }

input, select, textarea {
  width: 100%;
  padding: 11px 14px;
  border: 2px solid #e6dccf;
  border-radius: 10px;
  font-size: 1rem;
  font-family: inherit;
}
input:focus, select:focus, textarea:focus {
  outline: none;
  border-color: var(--coral);
}

.fila { display: flex; gap: 10px; }
.ayuda { color: var(--gris); font-size: 0.9rem; margin: 8px 0 0; }

.boton {
  display: inline-block;
  margin-top: 18px;
  padding: 11px 24px;
  background: var(--coral);
  color: var(--blanco);
  border: none;
  border-radius: 10px;
  font-size: 1rem;
  font-weight: 600;
  cursor: pointer;
  transition: background 0.2s;
}
.boton:hover { background: var(--coral-oscuro); }
.boton.secundario { background: var(--verde); margin-top: 0; }
.fila .boton { margin-top: 0; }

/* ---------- Mensajes ---------- */
.mensaje { padding: 12px 16px; border-radius: 10px; margin-bottom: 18px; font-weight: 600; }
.mensaje.ok { background: #d8f3ec; color: #1b6b60; }
.mensaje.error { background: #ffe0d9; color: #a53a20; }

/* ---------- Login ---------- */
.login { max-width: 420px; margin: 40px auto; text-align: center; }
.login form { text-align: left; }
.login .boton { width: 100%; }
.emoji-grande { font-size: 2.8rem; margin-bottom: 8px; }

/* ---------- Menú ---------- */
.menu {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
  gap: 18px;
}
.opcion {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 8px;
  padding: 26px 12px;
  background: var(--blanco);
  border-radius: 16px;
  font-weight: 600;
  text-align: center;
  box-shadow: 0 4px 16px rgba(38, 70, 83, 0.1);
  transition: transform 0.2s, box-shadow 0.2s;
}
.opcion span { font-size: 2.2rem; }
.opcion:hover { transform: translateY(-4px); box-shadow: 0 8px 22px rgba(38, 70, 83, 0.18); }
.opcion.salir { color: #a53a20; }

/* ---------- Mascotas ---------- */
.cuadricula {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(250px, 1fr));
  gap: 20px;
}
.mascota { text-align: center; margin-bottom: 0; }
.mascota .icono { font-size: 3.2rem; }
.etiqueta { color: var(--verde); font-weight: 600; margin: 0 0 10px; }
.estado { display: inline-block; padding: 4px 14px; border-radius: 20px; font-size: 0.85rem; font-weight: 700; }
.estado.disponible { background: #d8f3ec; color: #1b6b60; }
.estado.adoptada { background: #ffe9c7; color: #8a5a00; }

.busqueda { display: flex; gap: 10px; margin-bottom: 14px; }
.busqueda .boton { margin-top: 0; }
.vacio { color: var(--gris); font-style: italic; }

/* ---------- Tabla ---------- */
table { width: 100%; border-collapse: collapse; background: var(--blanco); border-radius: 12px; overflow: hidden; }
th { background: var(--oscuro); color: var(--blanco); text-align: left; }
th, td { padding: 12px 16px; }
tr:nth-child(even) td { background: #fbf4ea; }

/* ---------- Resumen ---------- */
.cifras { display: grid; grid-template-columns: repeat(auto-fit, minmax(160px, 1fr)); gap: 18px; }
.cifra { text-align: center; color: var(--gris); font-weight: 600; margin-bottom: 0; }
.cifra strong { display: block; font-size: 3rem; color: var(--coral); }
.cifras + .tarjeta { margin-top: 22px; }
.barra-progreso { background: #eadfce; border-radius: 20px; height: 18px; overflow: hidden; }
.barra-progreso div { background: var(--verde); height: 100%; border-radius: 20px; }

@media (max-width: 600px) {
  .barra { padding: 12px 16px; }
  .barra nav a { margin: 0 12px 0 0; }
  .busqueda { flex-direction: column; }
}
```

### `static/js/script.js`

```javascript
// script.js - Pequeñas mejoras de uso.
// Importante: Python (Flask) siempre vuelve a validar todo en el servidor.

// 1. Mostrar u ocultar la contraseña en el login
var botonVer = document.getElementById("ver-contrasena");
var campoContrasena = document.getElementById("contrasena");

if (botonVer && campoContrasena) {
  botonVer.addEventListener("click", function () {
    if (campoContrasena.type === "password") {
      campoContrasena.type = "text";
      botonVer.textContent = "Ocultar";
    } else {
      campoContrasena.type = "password";
      botonVer.textContent = "Mostrar";
    }
  });
}

// 2. Contador de caracteres de la descripción
var descripcion = document.getElementById("descripcion");
var contador = document.getElementById("contador");

if (descripcion && contador) {
  contador.textContent = descripcion.value.length;
  descripcion.addEventListener("input", function () {
    contador.textContent = descripcion.value.length;
  });
}

// 3. Pedir confirmación antes de marcar una mascota como adoptada
var formEstado = document.getElementById("form-estado");

if (formEstado) {
  formEstado.addEventListener("submit", function (evento) {
    var seguro = confirm("¿Seguro que quieres marcar esta mascota como adoptada?");
    if (!seguro) {
      evento.preventDefault();
    }
  });
}

// 4. Ocultar los mensajes verdes de éxito después de 5 segundos
var mensajesOk = document.querySelectorAll(".mensaje.ok");

if (mensajesOk.length > 0) {
  setTimeout(function () {
    for (var i = 0; i < mensajesOk.length; i++) {
      mensajesOk[i].style.display = "none";
    }
  }, 5000);
}
```

---

## 4. Explicación de las funciones

### Funciones auxiliares (`def`) en `app.py`

| Función | Qué hace |
|---|---|
| `sesion_iniciada()` | Devuelve `True` si el usuario ya inició sesión. Se usa al inicio de cada página protegida. |
| `elegir_icono(especie)` | Devuelve un emoji según la especie (perro, gato, conejo, ave u otro). |
| `buscar_mascota(id)` | Recorre la lista y devuelve la mascota con ese id, o `None` si no existe. |
| `generar_id()` | Busca el primer número de id libre usando un `while`. |
| `validar_edad(texto)` | Convierte el texto a número con `float`; si no es válido o está fuera de 0–30, devuelve un mensaje de error. |
| `lista_de(adoptadas)` | Devuelve las mascotas adoptadas (`True`) o las disponibles (`False`). |
| `contar_disponibles()` | Cuenta las mascotas que siguen disponibles. |
| `buscar_mascotas(texto)` | Filtra las disponibles por nombre o especie. |
| `buscar_solicitante(id)` | Devuelve quién pidió esa mascota (o "Sin solicitud registrada"). |
| `marcar_adoptada(id)` | Cambia `adoptada` a `True` y guarda el adoptante. |
| `solicitud_repetida(id, persona)` | Evita que la misma persona pida dos veces la misma mascota. |

### Rutas (páginas)

| Ruta | Requisito que cubre |
|---|---|
| `/login` | 1. Inicio de sesión con usuario y contraseña |
| `/menu` | 2. Menú principal |
| `/registrar` | 3. Registrar mascotas (nombre, especie, edad, descripción) |
| `/mascotas` | 4. Lista de disponibles y 5. Búsqueda por nombre o especie |
| `/solicitud` | 6. Registrar solicitudes de adopción |
| `/estado` | 7. Cambiar de disponible a adoptada |
| `/adoptadas` | 8. Mostrar las adoptadas |
| `/resumen` | 9. Cuántas siguen disponibles |
| `/logout` | 10. Cerrar sesión |

### JavaScript (`script.js`)
1. Botón **Mostrar/Ocultar** contraseña en el login.
2. **Contador de caracteres** de la descripción (máximo 120).
3. **Confirmación** (`confirm`) antes de marcar una mascota como adoptada.
4. Oculta los mensajes verdes de éxito después de 5 segundos.

---

## 5. Pruebas de funcionamiento

Probé el sistema con 58 verificaciones automáticas (todas pasaron) y revisé el diseño en capturas con Chrome. No probé el comportamiento del JavaScript en un navegador interactivo (botón Mostrar, confirmación, contador); conviene que lo pruebes tú con la tabla siguiente.

| # | Prueba | Entrada | Resultado esperado |
|---|---|---|---|
| 1 | Entrar sin iniciar sesión | Abrir `/menu` | Redirige a `/login` |
| 2 | Login vacío | Usuario y contraseña vacíos | "Escribe tu usuario y tu contraseña." |
| 3 | Login incorrecto | admin / mal | "Usuario o contraseña incorrectos." |
| 4 | Login correcto | admin / 1234 | Se muestra el menú principal |
| 5 | Registrar con campo vacío | Nombre vacío | "Todos los campos son obligatorios." |
| 6 | Edad inválida | `abc`, `-1`, `31` | Mensaje de error de edad |
| 7 | Registrar correcto | Luna, gato, 0.5, "Muy dormilona" | "Mascota registrada" y aparece en la lista |
| 8 | Buscar por nombre | `firu` | Solo aparece Firulais |
| 9 | Buscar por especie | `gato` | Aparecen los gatos |
| 10 | Búsqueda sin resultados | `dragon` | "No se encontraron mascotas" |
| 11 | Solicitud con nombre inválido | `Al` o `Ana123` | Error de nombre |
| 12 | Solicitud correcta | Firulais / Ana López | "Solicitud registrada" y aparece en la tabla |
| 13 | Solicitud repetida | Misma persona, misma mascota | "Esa persona ya pidió a esta mascota." |
| 14 | Marcar adoptada | Firulais | Desaparece de disponibles; adoptante = Ana López |
| 15 | Ver adoptadas | Abrir `/adoptadas` | Aparece Firulais con su adoptante |
| 16 | Contar disponibles | Abrir `/resumen` | Cifras y porcentaje correctos |
| 17 | Cerrar sesión | Clic en Cerrar sesión | Vuelve al login; `/menu` ya no abre |

**Pruebas de JavaScript (manuales):** botón *Mostrar* revela la contraseña; el contador sube al escribir la descripción; al cambiar a adoptada aparece una ventana de confirmación; *Cancelar* no cambia nada.

---

## 6. Dónde se usa cada tema del semestre

| Tema | Dónde se usa en el programa |
|---|---|
| **if / elif / else** | `login()`: `if` campos vacíos, `elif` datos correctos, `else` error. También en `registrar()`, `solicitud()` y `elegir_icono()`. |
| **while** | `generar_id()`: repite mientras el id ya esté ocupado, hasta encontrar uno libre. |
| **for** | `buscar_mascota()`, `contar_disponibles()`, `buscar_mascotas()`, `lista_de()`, `buscar_solicitante()`. |
| **in range** | `marcar_adoptada()`: `for i in range(len(mascotas))` para encontrar la posición de la mascota y modificarla. |
| **int** | Los ids (`int(request.form...)`), la edad entera (`int(edad)`), el porcentaje del resumen. |
| **str** | Nombre, especie y descripción; métodos `.strip()`, `.title()`, `.lower()`, `.isalpha()`. |
| **bool** | `adoptada` (`True`/`False`), `sesion_iniciada()`, `repetida` en `solicitud_repetida()`. |
| **float** | `validar_edad()` convierte con `float()` y acepta edades como 0.5. |
| **continue** | `contar_disponibles()` y `buscar_mascotas()` saltan las adoptadas; `solicitud_repetida()` salta las solicitudes de otras mascotas. |
| **break** | `buscar_mascota()` y `solicitud_repetida()` dejan de buscar en cuanto encuentran lo que buscaban. |
| **try-except** | `validar_edad()` (`ValueError` al convertir con `float()`), `solicitud()` y `estado()` (`ValueError` al convertir el id con `int()`). |
| **def** | Las 11 funciones auxiliares y todas las rutas de Flask. |

---

## 7. Guion para exponer el proyecto (≈ 6–8 minutos)

**1. Introducción (30 s)**
"Buenos días. Les presento mi *Sistema de Adopción de Mascotas*, hecho con Python, Flask, HTML, CSS y un poco de JavaScript. Sirve para administrar las mascotas de un refugio y registrar a las personas interesadas en adoptarlas."

**2. Estructura (45 s)**
"El proyecto tiene `app.py` con toda la lógica; la carpeta `templates` con las páginas HTML; y la carpeta `static` con el CSS y el JavaScript. No usé base de datos: los datos se guardan en dos listas, `mascotas` y `solicitudes`, y se borran al cerrar el programa."

**3. Demostración (3 min)**
1. "Entro con `admin` y `1234`. Primero pruebo un error para mostrar la validación." *(contraseña incorrecta, luego correcta; usar el botón Mostrar)*
2. "Este es el menú principal con todas las funciones."
3. "Registro una mascota: Luna, gato, 0.5 años." *(intentar una edad `abc` para mostrar el error)*
4. "Aquí están las disponibles. Busco por 'gato' y por 'firu'."
5. "Registro una solicitud de Ana López para Firulais."
6. "Marco a Firulais como adoptada; el sistema me pide confirmar (eso es JavaScript)."
7. "En *Adoptadas* aparece con su adoptante, y en *¿Cuántas quedan?* se actualizan los números."
8. "Cierro sesión."

**4. Temas del semestre (2 min)**
"Usé `if/elif/else` en el login y las validaciones. `while` en `generar_id()` para encontrar un id libre. `for` e `in range` para recorrer las listas; por ejemplo, `marcar_adoptada()` usa `range(len(mascotas))`. `break` y `continue` para detener o saltar elementos al buscar. Los tipos `int`, `str`, `bool` y `float` aparecen en ids, nombres, el estado adoptada y la edad. `try-except` evita que el programa se caiga con una edad mal escrita. Y todo está organizado con funciones `def`."

**5. Cierre (30 s)**
"El sistema cumple las 10 funciones pedidas y aplica los temas del semestre. Como mejora futura, los datos podrían guardarse en una base de datos para no perderse al apagar el programa. Gracias, ¿tienen preguntas?"

### Preguntas posibles
- **¿Por qué se pierden los datos al apagar?** Porque están en listas en memoria; el requisito era no usar base de datos.
- **¿Por qué validar también en Python si hay JavaScript?** Porque JavaScript corre en el navegador y el usuario puede desactivarlo o modificarlo; el servidor es el que debe confiar solo en lo que él mismo valida.
- **¿Por qué no usaste clases?** El proyecto pide no usar programación orientada a objetos; cada mascota es un diccionario dentro de una lista.
