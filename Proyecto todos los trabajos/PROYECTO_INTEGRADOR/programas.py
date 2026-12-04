"""Programas del proyecto: los scripts de consola adaptados para correr en la web.

Cada programa define sus campos (lo que antes pedía input()) y una función
que devuelve las líneas de salida (lo que antes hacía print()).
Los programas con estado (login con intentos, cajero) guardan su avance en la sesión.
"""
import math
from dataclasses import dataclass
from typing import Callable, Optional, Union

USUARIO = "alumno"
CLAVE = "python123"
MAX_INTENTOS = 3
DIGITOS = "0123456789ABCDEF"


class ErrorEntrada(Exception):
    """Dato inválido escrito por el usuario; se muestra como aviso."""


# ---------------------------------------------------------------- utilidades
def campo(name, label, tipo="text", default="", opciones=None, **extra):
    return {"name": name, "label": label, "tipo": tipo, "default": default,
            "opciones": opciones or [], **extra}


def _texto(datos, nombre):
    return (datos.get(nombre) or "").strip()


def _entero(datos, nombre, etiqueta, minimo=None, maximo=None):
    try:
        n = int(_texto(datos, nombre))
    except ValueError:
        raise ErrorEntrada(f"{etiqueta}: escribe un número entero.")
    if minimo is not None and n < minimo:
        raise ErrorEntrada(f"{etiqueta}: debe ser mayor o igual a {minimo}.")
    if maximo is not None and n > maximo:
        raise ErrorEntrada(f"{etiqueta}: debe ser menor o igual a {maximo}.")
    return n


def _decimal(datos, nombre, etiqueta, minimo=None):
    try:
        n = float(_texto(datos, nombre).replace(",", ""))
    except ValueError:
        raise ErrorEntrada(f"{etiqueta}: escribe un número.")
    if math.isnan(n) or math.isinf(n):
        raise ErrorEntrada(f"{etiqueta}: escribe un número válido.")
    if minimo is not None and n < minimo:
        raise ErrorEntrada(f"{etiqueta}: debe ser mayor o igual a {minimo}.")
    return n


def _dinero(x):
    return f"${x:,.2f}"


# ------------------------------------------------------------- actividades
def convertir(n, base):
    """Divisiones sucesivas, igual que 01_binario / 02_octal / 03_hexadecimal."""
    if n == 0:
        return "0", []
    resultado, pasos = "", []
    while n > 0:
        residuo = n % base
        pasos.append(f"{n} ÷ {base} = {n // base}, residuo {DIGITOS[residuo]}")
        resultado = DIGITOS[residuo] + resultado
        n //= base
    return resultado, pasos


def _ejecutar_conversion(base, nombre_base):
    def ejecutar(datos):
        n = _entero(datos, "numero", "Número", 0, 10**18)
        resultado, pasos = convertir(n, base)
        return ([f"{n} en {nombre_base} es: {resultado}", "",
                 "Pasos (divisiones sucesivas):"] + (pasos or ["El número es 0."]))
    return ejecutar


def _divisor_menor(n):
    i = 2
    while i * i <= n:
        if n % i == 0:
            return i
        i += 1
    return None


def ejecutar_primo(datos):
    n = _entero(datos, "numero", "Número", maximo=10**12)
    if n <= 1:
        return [f"{n}: No es primo (los primos empiezan en 2)."]
    d = _divisor_menor(n)
    if d is None:
        return [f"{n}: Es primo"]
    return [f"{n}: No es primo", f"Se puede dividir entre {d} ({n} = {d} × {n // d})."]


def ejecutar_primofib(datos):
    n = _entero(datos, "numero", "Número", maximo=10**12)
    if n <= 1 or _divisor_menor(n) is not None:
        return [f"{n}: No es primo"]
    a, b = 0, 1
    while a < n:
        a, b = b, a + b
    return [f"{n}: Es primo",
            "Está en Fibonacci" if a == n else "No está en Fibonacci"]


def ejecutar_nombre(datos):
    nombre = _texto(datos, "nombre")
    if not nombre or not nombre.replace(" ", "").isalpha():
        raise ErrorEntrada("Usa solo letras y no dejes el nombre vacío.")
    return [f"hola, {nombre.title()}"]


# --------------------------------------------------------------- prácticas
def ejecutar_calculadora(datos):
    op = _texto(datos, "operador")
    x = _decimal(datos, "n1", "Primer número")
    y = _decimal(datos, "n2", "Segundo número")
    if op == "+":
        r = x + y
    elif op == "-":
        r = x - y
    elif op == "*":
        r = x * y
    elif op == "/":
        if y == 0:
            raise ErrorEntrada("No se puede dividir entre cero.")
        r = x / y
    else:
        raise ErrorEntrada("Operador inválido.")
    return [f"{x:g} {op} {y:g} = {r:g}"]


def ejecutar_cuadrados(datos):
    inicio = _entero(datos, "inicio", "Inicio")
    fin = _entero(datos, "fin", "Fin")
    paso = _entero(datos, "paso", "Paso")
    if paso == 0:
        raise ErrorEntrada("Paso: no puede ser 0.")
    numeros = range(inicio, fin, paso)
    if len(numeros) > 500:
        raise ErrorEntrada("Son demasiados números (máximo 500).")
    if not numeros:
        return ["No hay números en ese rango."]
    return ["número  cuadrado"] + [f"{n:>6}  {n ** 2:>8}" for n in numeros]


def ejecutar_primos_1_100(datos):
    lineas = []
    for numero in range(1, 101):
        if numero <= 1:
            lineas.append(f"{numero} no es primo")
        elif _divisor_menor(numero) is None:
            lineas.append(f"{numero} es primo")
        else:
            lineas.append(f"{numero} no es primo")
    primos = [n for n in range(2, 101) if _divisor_menor(n) is None]
    return lineas + ["", f"Hay {len(primos)} primos del 1 al 100."]


def ejecutar_propina(datos):
    total = _decimal(datos, "total", "Total de la cuenta", 0)
    propina = _decimal(datos, "propina", "Porcentaje de propina", 0)
    personas = _entero(datos, "personas", "Personas", 1)
    total_propina = total * (propina / 100)
    total_cuenta = total + total_propina
    return [f"Total de la cuenta: {_dinero(total)}",
            f"Propina: {_dinero(total_propina)}",
            f"Total con propina: {_dinero(total_cuenta)}",
            f"Monto por persona: {_dinero(total_cuenta / personas)}"]


def ejecutar_logicos(datos):
    edad = _entero(datos, "edad", "Edad", 0, 150)
    credencial = "credencial" in datos
    adeudo = "adeudo" in datos
    es_mayor = edad >= 18
    sin_adeudo = not adeudo
    v07 = es_mayor or credencial and sin_adeudo
    v08 = es_mayor and credencial and sin_adeudo
    return [f"Mayor de edad: {es_mayor}",
            f"Credencial válida: {credencial}",
            f"Sin adeudo: {sin_adeudo}",
            "",
            "Versión con 'or' (07): mayor or (credencial and sin adeudo)",
            f"  Autorizado: {v07}",
            "Versión con 'and' (08): mayor and credencial and sin adeudo",
            f"  Autorizado: {v08}"]


def ejecutar_break_continue(datos):
    corte = _entero(datos, "corte", "Número de break")
    salto = _entero(datos, "salto", "Número de continue")
    lineas = ["Lista [4, 6, 8, 10, 12], se detiene al llegar a " + str(corte) + ":"]
    for numero in [4, 6, 8, 10, 12]:
        if numero == corte:
            lineas.append(f"  break en {numero}: el ciclo se detuvo")
            break
        lineas.append(f"  con break: {numero}")
    lineas += ["", f"Números del 1 al 5, se salta el {salto}:"]
    for n in range(1, 6):
        if n == salto:
            lineas.append(f"  continue en {n}: se saltó")
            continue
        lineas.append(f"  con continue: {n}")
    return lineas


def ejecutar_opcion(datos):
    opcion = _texto(datos, "opcion").upper()
    if opcion in ("A", "B", "C"):
        return [f"Elegiste {opcion}"]
    raise ErrorEntrada("Opción inválida, intenta de nuevo (A, B o C).")


def ejecutar_edad(datos):
    texto = _texto(datos, "edad")
    try:
        edad = int(texto)
    except ValueError:
        raise ErrorEntrada("Por favor, ingrese un número entero.")
    if not 0 <= edad <= 120:
        raise ErrorEntrada("Por favor, la edad debe de estar entre (0-120).")
    return [f"Edad registrada: {edad}"]


def ejecutar_condiciones(datos):
    pruebas = [("1", 1), ("0", 0), ("-1", -1), ("10000", 10000),
               ("10.5", 10.5), ("True", True), ("False", False)]
    lineas = [f"bool({texto}) → {bool(valor)}" for texto, valor in pruebas]
    valor = _texto(datos, "valor")
    if valor:
        lineas.append("")
        try:
            numero = int(valor)
        except ValueError:
            try:
                numero = float(valor)
            except ValueError:
                numero = None
        if numero is None:
            lineas.append(f"bool('{valor}') → True (una cadena con texto siempre es True)")
        else:
            lineas.append(f"bool({valor}) → {bool(numero)}")
    return lineas


# ------------------------------------------------------- programas con estado
CAMPOS_LOGIN = [
    campo("usuario", "Usuario", "text"),
    campo("clave", "Contraseña", "password"),
]
CAMPOS_CAJERO = [
    campo("opcion", "Opción", "select", "1", [
        ("1", "1. Consultar saldo"), ("2", "2. Depositar"),
        ("3", "3. Retirar"), ("4", "4. Salir")]),
    campo("monto", "Monto (para depositar o retirar)", "number",
          min="0", step="0.01", requerido=False),
]
AVISO_FIN = "La sesión ya terminó. Pulsa «Reiniciar» para empezar de nuevo."


def estado_login():
    return {"intentos": 0, "terminado": False}


def campos_login(estado):
    return [] if estado.get("terminado") else CAMPOS_LOGIN


def resumen_login(estado):
    return f"Intentos usados: {estado['intentos']} de {MAX_INTENTOS}"


def ejecutar_login_simple(datos):
    usuario = _texto(datos, "usuario").lower()
    clave = datos.get("clave", "")
    if usuario == USUARIO and clave == CLAVE:
        return ["Bienvenido"]
    return ["usuario o contraseña incorrectos"]


def ejecutar_login(datos, estado):
    estado = dict(estado)
    if estado["terminado"]:
        return [AVISO_FIN], estado
    estado["intentos"] += 1
    if datos.get("usuario", "") == USUARIO and datos.get("clave", "") == CLAVE:
        estado["terminado"] = True
        return ["Bienvenido"], estado
    if estado["intentos"] >= MAX_INTENTOS:
        estado["terminado"] = True
        return ["usuario o contraseña incorrectos",
                "Se han agotado los intentos"], estado
    return [f"usuario o contraseña incorrectos "
            f"(intento {estado['intentos']} de {MAX_INTENTOS})"], estado


def _accion_cajero(estado, datos):
    opcion = _texto(datos, "opcion")
    if opcion == "1":
        return [f"Saldo: {_dinero(estado['saldo'])}"]
    if opcion in ("2", "3"):
        monto = _decimal(datos, "monto", "Monto", 0)
        if monto <= 0:
            raise ErrorEntrada("Monto: debe ser mayor que 0.")
        if opcion == "2":
            estado["saldo"] += monto
            return ["Depósito realizado", f"Saldo: {_dinero(estado['saldo'])}"]
        if monto > estado["saldo"]:
            return ["Fondos insuficientes", f"Saldo: {_dinero(estado['saldo'])}"]
        estado["saldo"] -= monto
        return ["Retiro realizado", f"Saldo: {_dinero(estado['saldo'])}"]
    if opcion == "4":
        estado["terminado"] = True
        return ["Saliendo del cajero automático..."]
    return ["Opción inválida"]


def estado_cajero():
    return {"saldo": 0.0, "terminado": False}


def campos_cajero(estado):
    return [] if estado.get("terminado") else CAMPOS_CAJERO


def resumen_cajero(estado):
    return f"Saldo actual: {_dinero(estado['saldo'])}"


def ejecutar_cajero(datos, estado):
    estado = dict(estado)
    if estado["terminado"]:
        return [AVISO_FIN], estado
    lineas = _accion_cajero(estado, datos)
    return lineas, estado


def estado_reto():
    return {"intentos": 0, "autenticado": False, "saldo": 0.0, "terminado": False}


def campos_reto(estado):
    if estado.get("terminado"):
        return []
    return CAMPOS_CAJERO if estado.get("autenticado") else CAMPOS_LOGIN


def resumen_reto(estado):
    if estado["autenticado"]:
        return f"Sesión iniciada · Saldo actual: {_dinero(estado['saldo'])}"
    return f"Intentos usados: {estado['intentos']} de {MAX_INTENTOS}"


def ejecutar_reto(datos, estado):
    estado = dict(estado)
    if estado["terminado"]:
        return [AVISO_FIN], estado
    if estado["autenticado"]:
        return _accion_cajero(estado, datos), estado
    estado["intentos"] += 1
    if datos.get("usuario", "") == USUARIO and datos.get("clave", "") == CLAVE:
        estado["autenticado"] = True
        return ["Bienvenido", "Bienvenido al cajero automático. Elige una opción."], estado
    if estado["intentos"] >= MAX_INTENTOS:
        estado["terminado"] = True
        return ["usuario o contraseña incorrectos",
                "Se han agotado los intentos"], estado
    return [f"usuario o contraseña incorrectos "
            f"(intento {estado['intentos']} de {MAX_INTENTOS})"], estado


# ----------------------------------------------------------------- registro
@dataclass
class Programa:
    id: str
    titulo: str
    descripcion: str
    origen: str
    grupo: str
    campos: Union[list, Callable]
    ejecutar: Callable
    estado_inicial: Optional[Callable] = None
    resumen: Optional[Callable] = None


_NUM = lambda label="Número": [campo("numero", label, "number", min="0", step="1")]  # noqa: E731
PISTA_LOGIN = f" Pista: usuario «{USUARIO}», contraseña «{CLAVE}»."

LISTA = [
    # Actividades: conversiones y primos
    Programa("binario", "Convertir a binario",
             "Pasa un número entero a base 2 con divisiones sucesivas.",
             "01_binario.py · 04_binario_compacto.py", "Conversiones y primos",
             _NUM(), _ejecutar_conversion(2, "binario")),
    Programa("octal", "Convertir a octal",
             "Pasa un número entero a base 8.",
             "02_octal.py · 05_octal_compacto.py", "Conversiones y primos",
             _NUM(), _ejecutar_conversion(8, "octal")),
    Programa("hexadecimal", "Convertir a hexadecimal",
             "Pasa un número entero a base 16 (con letras A-F).",
             "03_hexadecimal.py · 06_hexadecimal_compacto.py", "Conversiones y primos",
             _NUM(), _ejecutar_conversion(16, "hexadecimal")),
    Programa("primo", "¿Es primo?",
             "Dice si un número es primo y, si no, entre qué se divide.",
             "07_primo.py", "Conversiones y primos", _NUM(), ejecutar_primo),
    Programa("primo-fibonacci", "Primo y Fibonacci",
             "Revisa si un número es primo y, si lo es, si pertenece a la serie de Fibonacci.",
             "08_primofibonacci.py", "Conversiones y primos", _NUM(), ejecutar_primofib),
    Programa("nombre", "Validar nombre",
             "Acepta solo letras y espacios, y saluda con el nombre bien escrito.",
             "13_strval.py", "Conversiones y primos",
             [campo("nombre", "Nombre", "text", placeholder="carlos andre")],
             ejecutar_nombre),
    # Prácticas
    Programa("calculadora", "Calculadora",
             "Elige un operador y dos números.",
             "02_operados.py", "Operadores, ciclos y validación",
             [campo("operador", "Operador", "select", "+",
                    [("+", "+ suma"), ("-", "- resta"), ("*", "* multiplicación"), ("/", "/ división")]),
              campo("n1", "Primer número", "number", step="any"),
              campo("n2", "Segundo número", "number", step="any")],
             ejecutar_calculadora),
    Programa("cuadrados", "Tabla de cuadrados",
             "Recorre un rango con un paso y muestra el cuadrado de cada número (el fin no se incluye).",
             "03_for.py · 04_for1-100.py", "Operadores, ciclos y validación",
             [campo("inicio", "Inicio", "number", "0"),
              campo("fin", "Fin", "number", "7"),
              campo("paso", "Paso", "number", "3")],
             ejecutar_cuadrados),
    Programa("primos-100", "Primos del 1 al 100",
             "Muestra si cada número del 1 al 100 es primo.",
             "05_for1-100_primo.py", "Operadores, ciclos y validación", [], ejecutar_primos_1_100),
    Programa("propina", "Cuenta con propina",
             "Calcula la propina y cuánto paga cada persona.",
             "06_reto.py", "Operadores, ciclos y validación",
             [campo("total", "Total de la cuenta", "number", min="0", step="0.01"),
              campo("propina", "Porcentaje de propina", "number", "10", min="0", step="any"),
              campo("personas", "Personas que van a pagar", "number", "1", min="1", step="1")],
             ejecutar_propina),
    Programa("logicos", "Operadores lógicos",
             "Compara la autorización con 'or' (07) y con 'and' (08).",
             "07_operadoreslogicos.py · 08_ifoperadoreslogicos.py", "Operadores, ciclos y validación",
             [campo("edad", "Edad", "number", "19", min="0"),
              campo("credencial", "Tiene credencial", "checkbox", True),
              campo("adeudo", "Tiene adeudo", "checkbox", False)],
             ejecutar_logicos),
    Programa("break-continue", "break y continue",
             "Cambia los números y mira cómo se corta o se salta el ciclo.",
             "09_break-continue.py", "Operadores, ciclos y validación",
             [campo("corte", "Cortar (break) al llegar a", "number", "10"),
              campo("salto", "Saltar (continue) el", "number", "3")],
             ejecutar_break_continue),
    Programa("opcion", "Elegir A, B o C",
             "Solo acepta A, B o C (sin importar mayúsculas).",
             "10_while-break.py", "Operadores, ciclos y validación",
             [campo("opcion", "Elige A, B o C", "text", maxlength="5")], ejecutar_opcion),
    Programa("edad", "Validar edad",
             "Pide una edad entre 0 y 120 y revisa que sea un entero.",
             "11_tryexcept.py · 12_sintyexcept.py", "Operadores, ciclos y validación",
             [campo("edad", "Edad", "text")], ejecutar_edad),
    Programa("condiciones", "Verdadero o falso (bool)",
             "Muestra bool() de varios valores y prueba el que tú escribas.",
             "condiciones.py", "Operadores, ciclos y validación",
             [campo("valor", "Tu valor (opcional)", "text", requerido=False)],
             ejecutar_condiciones),
    # Login y cajero
    Programa("login", "Login",
             "Revisa usuario y contraseña (el usuario no distingue mayúsculas)." + PISTA_LOGIN,
             "14_login.py", "Login y cajero", CAMPOS_LOGIN, ejecutar_login_simple),
    Programa("login-intentos", "Login con 3 intentos",
             "Tienes 3 intentos para entrar." + PISTA_LOGIN,
             "15_login.py", "Login y cajero", campos_login, ejecutar_login,
             estado_login, resumen_login),
    Programa("cajero", "Cajero automático",
             "Consulta saldo, deposita, retira y sal. El saldo empieza en $0.00.",
             "16_cajero.py", "Login y cajero", campos_cajero, ejecutar_cajero,
             estado_cajero, resumen_cajero),
    Programa("reto-cajero", "Reto: login + cajero",
             "Primero el login con 3 intentos y, si entras, el cajero automático." + PISTA_LOGIN,
             "17_retocajero.py", "Login y cajero", campos_reto, ejecutar_reto,
             estado_reto, resumen_reto),
]

PROGRAMAS = {p.id: p for p in LISTA}
