import tkinter as tk
from tkinter import messagebox
import cmath
import math

# ---------- Paleta ----------
BG = "#0f172a"
CARD = "#1e293b"
INPUT = "#334155"
BORDER = "#475569"
TEXT = "#f1f5f9"
MUTED = "#94a3b8"
ACCENT = "#6366f1"
ACCENT_H = "#818cf8"
CYAN = "#22d3ee"
OK = "#34d399"
WARN = "#fbbf24"

W = 480


def hex_to_rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def lerp_color(c1, c2, t):
    r1, g1, b1 = hex_to_rgb(c1)
    r2, g2, b2 = hex_to_rgb(c2)
    return "#%02x%02x%02x" % (int(r1 + (r2 - r1) * t),
                              int(g1 + (g2 - g1) * t),
                              int(b1 + (b2 - b1) * t))


def fmt(n):
    """Formatea números reales o complejos."""
    if isinstance(n, complex):
        if abs(n.imag) < 1e-12:
            n = n.real
        else:
            re, im = n.real + 0.0, n.imag + 0.0
            return f"{re:.4f} {'+' if im >= 0 else '-'} {abs(im):.4f}i"
    n += 0.0
    return f"{n:.4f}".rstrip("0").rstrip(".")


# ---------- Gráfica ----------
def dibujar(a, b, c, raices_reales):
    plot.delete("all")
    pw, ph = int(plot["width"]), int(plot["height"])
    pad = 26

    xv = -b / (2 * a)
    yv = c - b ** 2 / (4 * a)

    if raices_reales:
        span = max(abs(raices_reales[0] - xv), abs(raices_reales[1] - xv)) * 1.7
        span = max(span, 1.5)
    else:
        span = max(3.0, abs(xv) * 0.5 + 2)
    x_min, x_max = xv - span, xv + span

    n = 160
    xs = [x_min + (x_max - x_min) * i / n for i in range(n + 1)]
    ys = [a * x * x + b * x + c for x in xs]
    y_min, y_max = min(ys + [0]), max(ys + [0])
    if y_max - y_min < 1e-9:
        y_min, y_max = y_min - 1, y_max + 1
    m = (y_max - y_min) * 0.12
    y_min, y_max = y_min - m, y_max + m

    def px(x):
        return pad + (x - x_min) / (x_max - x_min) * (pw - 2 * pad)

    def py(y):
        return ph - pad - (y - y_min) / (y_max - y_min) * (ph - 2 * pad)

    for i in range(1, 6):
        gx = pad + i * (pw - 2 * pad) / 6
        gy = pad + i * (ph - 2 * pad) / 6
        plot.create_line(gx, pad, gx, ph - pad, fill="#27354d")
        plot.create_line(pad, gy, pw - pad, gy, fill="#27354d")

    plot.create_line(pad, py(0), pw - pad, py(0), fill=MUTED)
    ax_x = px(0) if x_min <= 0 <= x_max else pad
    plot.create_line(ax_x, pad, ax_x, ph - pad, fill=MUTED)

    puntos = []
    for x, y in zip(xs, ys):
        puntos += [px(x), py(y)]
    plot.create_line(*puntos, fill=ACCENT, width=6, smooth=True)
    plot.create_line(*puntos, fill=CYAN, width=3, smooth=True)

    r = 5
    plot.create_oval(px(xv) - r, py(yv) - r, px(xv) + r, py(yv) + r,
                     fill=WARN, outline=BG, width=2)
    plot.create_text(px(xv), py(yv) + (-16 if a < 0 else 16),
                     text="vértice", fill=WARN, font=("Segoe UI", 8))

    for i, rx in enumerate(raices_reales):
        plot.create_oval(px(rx) - r, py(0) - r, px(rx) + r, py(0) + r,
                         fill=OK, outline=BG, width=2)
        plot.create_text(px(rx), py(0) + 16, text=f"x{i + 1}",
                         fill=OK, font=("Segoe UI", 8, "bold"))


# ---------- Lógica ----------
def add(txt="", tag=None):
    salida.insert(tk.END, txt + "\n", tag)


def resolver(event=None):
    try:
        a = float(entry_a.get().replace(",", "."))
        b = float(entry_b.get().replace(",", "."))
        c = float(entry_c.get().replace(",", "."))
    except ValueError:
        messagebox.showerror("Error", "Ingresa valores numéricos válidos en a, b y c.")
        return

    salida.config(state="normal")
    salida.delete("1.0", tk.END)
    plot.delete("all")

    add(f"Ecuación:  {fmt(a)}x² + {fmt(b)}x + {fmt(c)} = 0", "eq")
    add()

    if a == 0:
        add("a = 0 → no es cuadrática, es lineal.", "warn")
        if b == 0:
            add("Sin solución." if c != 0 else "Infinitas soluciones.", "root")
        else:
            add(f"x = -c/b = {fmt(-c / b)}", "root")
    else:
        d = b ** 2 - 4 * a * c
        add("Fórmula:  x = (-b ± √(b² - 4ac)) / 2a", "muted")
        add(f"Discriminante:  Δ = b² - 4ac = {fmt(d)}", "muted")

        if d > 0:
            add("Δ > 0 → dos soluciones reales distintas.", "ok")
        elif d == 0:
            add("Δ = 0 → una solución real doble.", "warn")
        else:
            add("Δ < 0 → dos soluciones complejas conjugadas.", "cyan")
        add()

        raiz = math.sqrt(d) if d >= 0 else cmath.sqrt(d)
        x1 = (-b + raiz) / (2 * a)
        x2 = (-b - raiz) / (2 * a)
        add(f"x₁ = {fmt(x1)}", "root")
        add(f"x₂ = {fmt(x2)}", "root")
        add()
        add(f"Vértice:  ({fmt(-b / (2 * a))}, {fmt(c - b ** 2 / (4 * a))})", "warn")

        reales = [x1, x2] if d >= 0 else []
        dibujar(a, b, c, reales)

    salida.config(state="disabled")


def limpiar():
    for e in (entry_a, entry_b, entry_c):
        e.delete(0, tk.END)
    salida.config(state="normal")
    salida.delete("1.0", tk.END)
    salida.config(state="disabled")
    plot.delete("all")
    entry_a.focus()


# ---------- Ventana ----------
ventana = tk.Tk()
ventana.title("Calculadora de Ecuación Cuadrática")
ventana.geometry(f"{W}x800")
ventana.configure(bg=BG)
ventana.resizable(False, False)

# Encabezado con degradado
header = tk.Canvas(ventana, width=W, height=120, highlightthickness=0, bd=0)
header.pack()
for i in range(W):
    header.create_line(i, 0, i, 120, fill=lerp_color(ACCENT, "#06b6d4", i / W))
deco = []
for i in range(0, W + 1, 6):
    x = (i - W / 2) / 90
    deco += [i, 150 - 28 * x * x - 10]
header.create_line(*deco, fill="#e0e7ff", width=2, smooth=True)
header.create_text(W / 2, 42, text="Ecuación Cuadrática",
                   fill="white", font=("Segoe UI", 20, "bold"))
header.create_text(W / 2, 74, text="ax² + bx + c = 0",
                   fill="#e0e7ff", font=("Segoe UI", 12))

# Entradas
tarjeta = tk.Frame(ventana, bg=CARD)
tarjeta.pack(fill="x", padx=20, pady=(16, 8))
tarjeta.columnconfigure((0, 1, 2), weight=1)

entradas = []
for col, letra in enumerate(("a", "b", "c")):
    tk.Label(tarjeta, text=f"Coeficiente {letra}", bg=CARD, fg=MUTED,
             font=("Segoe UI", 9)).grid(row=0, column=col, pady=(12, 2))
    e = tk.Entry(tarjeta, width=9, justify="center", font=("Segoe UI", 14),
                 bg=INPUT, fg=TEXT, insertbackground=TEXT, relief="flat",
                 highlightthickness=2, highlightbackground=BORDER,
                 highlightcolor=ACCENT)
    e.grid(row=1, column=col, padx=10, pady=(0, 14), ipady=5)
    entradas.append(e)
entry_a, entry_b, entry_c = entradas


def boton(parent, texto, cmd, bg, hover):
    b = tk.Button(parent, text=texto, command=cmd, bg=bg, fg="white",
                  activebackground=hover, activeforeground="white",
                  relief="flat", bd=0, cursor="hand2", width=11,
                  font=("Segoe UI", 10, "bold"), pady=8)
    b.bind("<Enter>", lambda _: b.config(bg=hover))
    b.bind("<Leave>", lambda _: b.config(bg=bg))
    return b


fila_btn = tk.Frame(ventana, bg=BG)
fila_btn.pack(pady=6)
boton(fila_btn, "Resolver", resolver, ACCENT, ACCENT_H).grid(row=0, column=0, padx=6)
boton(fila_btn, "Limpiar", limpiar, "#475569", "#64748b").grid(row=0, column=1, padx=6)
boton(fila_btn, "Salir", ventana.destroy, "#be3a4a", "#e0546a").grid(row=0, column=2, padx=6)

# Resultado paso a paso
salida = tk.Text(ventana, height=11, width=48, font=("Consolas", 10),
                 bg=CARD, fg=TEXT, relief="flat", bd=0, padx=16, pady=12,
                 highlightthickness=0, state="disabled", cursor="arrow")
salida.pack(padx=20, pady=8, fill="x")
salida.tag_configure("eq", foreground=TEXT, font=("Consolas", 11, "bold"))
salida.tag_configure("muted", foreground=MUTED)
salida.tag_configure("ok", foreground=OK)
salida.tag_configure("warn", foreground=WARN)
salida.tag_configure("cyan", foreground=CYAN)
salida.tag_configure("root", foreground=TEXT, font=("Consolas", 13, "bold"))

# Gráfica
plot = tk.Canvas(ventana, width=W - 40, height=200, bg=CARD,
                 highlightthickness=0, bd=0)
plot.pack(padx=20, pady=(0, 16))

ventana.bind("<Return>", resolver)

# Ejemplo inicial para que se vea el diseño al abrir
for e, v in zip(entradas, ("1", "-2", "-3")):
    e.insert(0, v)
resolver()
entry_a.focus()

ventana.mainloop()