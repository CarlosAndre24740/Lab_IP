# Proyecto Integrador

Sitio web hecho con Flask con los ejercicios de Python del curso.
Página de Carlos Andre Castanon Davila · 1°B.

## Secciones

- **Actividades**: todos los códigos (`.py`), para leer, copiar y descargar.
- **Programas**: los mismos ejercicios funcionando en la página (conversiones de base, primos, calculadora, propina, login, cajero automático, etc.).

## Estructura

- `app.py`: aplicación Flask y rutas.
- `programas.py`: la lógica de cada programa (campos de entrada y resultado).
- `templates/`: páginas HTML (inicio, actividades, programas).
- `static/`: CSS, JavaScript e imágenes.
- `archivos/codigos/actividades/` y `archivos/codigos/practicas/`: los scripts originales.
- `contenido/`: espacio reservado para textos de actividades, prácticas y proyectos.

## Cómo ejecutarlo

```bash
pip install -r requirements.txt
python app.py
```

Abre http://127.0.0.1:5000 en el navegador.

## Agregar cosas nuevas

- Un código nuevo: copia el `.py` a `archivos/codigos/actividades/` o `archivos/codigos/practicas/`; aparece solo en Actividades.
- Un programa nuevo: agrega su función y un `Programa(...)` en `programas.py`.

Para el login del cajero: usuario `alumno`, contraseña `python123`.
