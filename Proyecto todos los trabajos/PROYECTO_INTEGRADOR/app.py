import os
from pathlib import Path

from flask import (Flask, abort, render_template, request, send_from_directory,
                   session)

from programas import LISTA, PROGRAMAS, ErrorEntrada

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "proyecto-integrador-dev")

BASE = Path(__file__).parent
CODIGOS = BASE / "archivos" / "codigos"
CATEGORIAS = {
    "actividades": "Actividades: conversiones y primos",
    "practicas": "Prácticas: ciclos, lógica, login y cajero",
}


def listar_codigos(categoria):
    """Devuelve los scripts .py de una carpeta de códigos, ordenados por nombre."""
    return sorted(p.name for p in (CODIGOS / categoria).glob("*.py"))


@app.route("/")
def index():
    return render_template(
        "index.html",
        total_codigos=sum(len(listar_codigos(c)) for c in CATEGORIAS),
        total_programas=len(LISTA),
    )


# ------------------------------------------------------------ Actividades
@app.route("/actividades")
def actividades():
    grupos = [(titulo, cat, listar_codigos(cat)) for cat, titulo in CATEGORIAS.items()]
    return render_template("actividades.html", grupos=grupos)


@app.route("/codigo/<categoria>/<nombre>")
def ver_codigo(categoria, nombre):
    if categoria not in CATEGORIAS:
        abort(404)
    ruta = (CODIGOS / categoria / nombre).resolve()
    # Evita salirse de la carpeta de códigos
    if CODIGOS.resolve() not in ruta.parents or not ruta.is_file():
        abort(404)
    return render_template("codigo.html", categoria=categoria, nombre=nombre,
                           codigo=ruta.read_text(encoding="utf-8"))


@app.route("/descargar/<categoria>/<nombre>")
def descargar(categoria, nombre):
    if categoria not in CATEGORIAS:
        abort(404)
    return send_from_directory(CODIGOS / categoria, nombre, as_attachment=True)


# --------------------------------------------------------------- Programas
@app.route("/programas")
def programas():
    grupos = {}
    for p in LISTA:
        grupos.setdefault(p.grupo, []).append(p)
    return render_template("programas.html", grupos=grupos)


@app.route("/programa/<pid>", methods=["GET", "POST"])
def programa(pid):
    prog = PROGRAMAS.get(pid)
    if prog is None:
        abort(404)

    con_estado = prog.estado_inicial is not None
    clave = f"estado_{pid}"
    estado = session.get(clave) if con_estado else None
    if con_estado and estado is None:
        estado = prog.estado_inicial()

    datos, salida, error = {}, None, None
    if request.method == "POST":
        if con_estado and request.form.get("reiniciar"):
            estado = prog.estado_inicial()
            session[clave] = estado
        else:
            datos = request.form.to_dict()
            try:
                if con_estado:
                    salida, estado = prog.ejecutar(datos, estado)
                    session[clave] = estado
                else:
                    salida = prog.ejecutar(datos)
            except ErrorEntrada as e:
                error = str(e)

    campos = prog.campos(estado) if callable(prog.campos) else prog.campos
    resumen = prog.resumen(estado) if con_estado and prog.resumen else None
    # La contraseña nunca se vuelve a mostrar en el formulario
    datos.pop("clave", None)
    return render_template("programa.html", prog=prog, campos=campos, datos=datos,
                           salida=salida, error=error, resumen=resumen,
                           con_estado=con_estado)


if __name__ == "__main__":
    app.run(debug=True)
