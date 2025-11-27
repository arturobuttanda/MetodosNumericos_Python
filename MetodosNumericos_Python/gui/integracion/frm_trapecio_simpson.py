import tkinter as tk
from tkinter import ttk, messagebox
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np
from dataclasses import dataclass

from backend.integracion import trapecio_simple, calcular_cota_error_segmento
from backend.utils import parse_function


@dataclass
class SegmentoInfo:
    inicio: float
    fin: float
    metodo: str
    valor: float


class FormularioTrapecioSimpson(tk.Toplevel):
    """Formulario para Trapecio-Simpson (Puntos Desiguales)."""

    def __init__(self, master=None):
        super().__init__(master)
        self.title("Trapecio-Simpson - Integración Puntos Desiguales")
        self.geometry("1100x700")

        self.funcion_var = tk.StringVar(value="sin(x)")
        self.xpoints_var = tk.StringVar(value="0, 0.12, 0.22, 0.32, 0.36, 0.40, 0.44, 0.54, 0.7")
        self.valores_var = tk.StringVar(value="")

        self.crear_widgets()

    def crear_widgets(self):
        left = ttk.Frame(self)
        left.pack(side='left', fill='y', padx=10, pady=10)

        ttk.Label(left, text='Modo de Entrada', font=('Segoe UI', 10, 'bold')).pack(anchor='w')
        self.modo = tk.StringVar(value='func')
        ttk.Radiobutton(left, text='Evaluar Función', variable=self.modo, value='func').pack(anchor='w')
        ttk.Radiobutton(left, text='Valores f(x) dados', variable=self.modo, value='vals').pack(anchor='w')

        ttk.Label(left, text='Función:').pack(anchor='w', pady=(10,0))
        ttk.Entry(left, textvariable=self.funcion_var, width=30).pack(anchor='w')

        ttk.Label(left, text='Puntos x (separados por coma):').pack(anchor='w', pady=(10,0))
        ttk.Entry(left, textvariable=self.xpoints_var, width=40).pack(anchor='w')
        ttk.Label(left, text='Valores f(x) (separados por coma):').pack(anchor='w', pady=(6,0))
        ttk.Entry(left, textvariable=self.valores_var, width=40).pack(anchor='w')

        btn_frame = ttk.Frame(left)
        btn_frame.pack(pady=10)
        ttk.Button(btn_frame, text='Calcular', command=self.calcular).pack(side='left', padx=5)
        ttk.Button(btn_frame, text='Graficar', command=self.graficar).pack(side='left', padx=5)
        ttk.Button(btn_frame, text='Cerrar', command=self.destroy).pack(side='left', padx=5)

        ttk.Label(left, text='Tabla de Evaluaciones', font=('Segoe UI', 10, 'bold')).pack(anchor='w', pady=(15,0))
        self.table = tk.Text(left, width=50, height=12)
        self.table.pack()

        ttk.Label(left, text='Segmentos y Métodos Aplicados', font=('Segoe UI', 10, 'bold')).pack(anchor='w', pady=(10,0))
        self.segs_text = tk.Text(left, width=50, height=12)
        self.segs_text.pack()

        ttk.Label(left, text='Resultado Total', font=('Segoe UI', 10, 'bold')).pack(anchor='w', pady=(10,0))
        self.result_text = tk.Text(left, width=50, height=4)
        self.result_text.pack()

        # Gráfica
        fig, self.ax = plt.subplots(figsize=(6,5))
        self.fig = fig
        canvas = FigureCanvasTkAgg(fig, master=self)
        canvas.get_tk_widget().pack(side='right', fill='both', expand=True)
        self.canvas = canvas

    def parse_points(self, s):
        try:
            parts = [p.strip() for p in s.split(',') if p.strip()!='']
            xs = [float(p) for p in parts]
            return np.array(xs)
        except Exception as e:
            raise ValueError('Error al parsear puntos: ' + str(e))

    def calcular(self):
        modo = self.modo.get()
        try:
            xs = self.parse_points(self.xpoints_var.get())
            if xs.size < 2:
                messagebox.showerror('Error', 'Se necesitan al menos 2 puntos x')
                return
            if modo == 'func':
                f = parse_function(self.funcion_var.get())
                ys = np.array([f(x) for x in xs])
            else:
                # Modo: valores f(x) dados
                vals_text = self.valores_var.get().strip()
                if not vals_text:
                    messagebox.showerror('Error', 'Debe ingresar los valores f(x) separados por coma')
                    return
                parts = [p.strip() for p in vals_text.split(',') if p.strip()!='']
                if len(parts) != len(xs):
                    messagebox.showerror('Error', f'Número de valores ({len(parts)}) distinto al número de puntos x ({len(xs)})')
                    return
                ys = np.array([float(p) for p in parts])

            # Construir tabla
            self.table.delete('1.0', tk.END)
            for i, (x,y) in enumerate(zip(xs, ys)):
                self.table.insert(tk.END, f"{i:2d} | {x: .6f} | {y: .8f}\n")

            # Procesar segmentos: decidir por cada tramo si usar Simpson 1/3, Simpson 3/8 o Trapecio
            i = 0
            segmentos = []
            total = 0.0
            total_cota = 0.0
            any_cota_missing = False
            seg_idx = 1
            tol = 1e-6
            rel_tol_38 = 1e-3

            while i < len(xs) - 1:
                # calcular tamaños de subintervalos
                h1 = xs[i+1] - xs[i]
                # intentar Simpson 1/3 (dos subintervalos con h iguales)
                if i + 2 < len(xs):
                    h2 = xs[i+2] - xs[i+1]
                else:
                    h2 = None

                # intentar Simpson 3/8 (tres subintervalos iguales: necesita i+3)
                if i + 3 < len(xs):
                    h3 = xs[i+3] - xs[i+2]
                else:
                    h3 = None

                used = False
                rel_tol_38 = 1e-3

                # Prefer Simpson 3/8 when three consecutive subintervals have (approximately) same h (use looser rel tol)
                if h2 is not None and h3 is not None and abs(h1 - h2) <= max(tol, rel_tol_38 * max(abs(h1), abs(h2))) and abs(h2 - h3) <= max(tol, rel_tol_38 * max(abs(h2), abs(h3))):
                    x0, x1, x2, x3 = xs[i], xs[i+1], xs[i+2], xs[i+3]
                    f0, f1, f2, f3 = ys[i], ys[i+1], ys[i+2], ys[i+3]
                    h = (x3 - x0) / 3.0
                    val = (3.0 * h / 8.0) * (f0 + 3.0 * f1 + 3.0 * f2 + f3)
                    # comparar con trapecios
                    trap_a = trapecio_simple(lambda t: np.interp(t, xs, ys), x0, x1)
                    trap_b = trapecio_simple(lambda t: np.interp(t, xs, ys), x1, x2)
                    trap_c = trapecio_simple(lambda t: np.interp(t, xs, ys), x2, x3)
                    Et = abs(val - (trap_a + trap_b + trap_c))
                    cota = calcular_cota_error_segmento(self.funcion_var.get(), float(x0), float(x3), 'simpson38')
                    segmentos.append((seg_idx, x0, x3, 'Simpson 3/8', float(val), Et, cota))
                    total += val
                    if cota is None:
                        any_cota_missing = True
                    else:
                        total_cota += float(cota)
                    i += 3
                    seg_idx += 1
                    used = True

                # Si no se pudo usar Simpson 3/8, probar Simpson 1/3 cuando dos subintervalos tienen h parecido
                if (not used) and h2 is not None and abs(h1 - h2) <= max(tol, 1e-6 * max(abs(h1), abs(h2))):
                    x0, x1, x2 = xs[i], xs[i+1], xs[i+2]
                    f0, f1, f2 = ys[i], ys[i+1], ys[i+2]
                    h = (x2 - x0) / 2.0
                    val = (h / 3.0) * (f0 + 4.0 * f1 + f2)
                    # error estimado comparando con suma de trapecios en los dos subintervalos
                    trap_a = trapecio_simple(lambda t: np.interp(t, xs, ys), x0, x1)
                    trap_b = trapecio_simple(lambda t: np.interp(t, xs, ys), x1, x2)
                    Et = abs(val - (trap_a + trap_b))
                    cota = calcular_cota_error_segmento(self.funcion_var.get(), float(x0), float(x2), 'simpson13')
                    segmentos.append((seg_idx, x0, x2, 'Simpson 1/3', float(val), Et, cota))
                    total += val
                    if cota is None:
                        any_cota_missing = True
                    else:
                        total_cota += float(cota)
                    i += 2
                    seg_idx += 1
                    used = True

                # Si no se aplicaron Simpson, aplicar trapecio simple
                if not used:
                    x0, x1 = xs[i], xs[i+1]
                    f0, f1 = ys[i], ys[i+1]
                    val = trapecio_simple(lambda t: np.interp(t, xs, ys), x0, x1)
                    Et = None
                    cota = calcular_cota_error_segmento(self.funcion_var.get(), float(x0), float(x1), 'trapecio')
                    segmentos.append((seg_idx, x0, x1, 'Trapecio', float(val), Et, cota))
                    total += val
                    if cota is None:
                        any_cota_missing = True
                    else:
                        total_cota += float(cota)
                    i += 1
                    seg_idx += 1

            # Mostrar segmentos en formato enumerado y con cota/Et
            self.segs_text.delete('1.0', tk.END)
            for s in segmentos:
                idx, a_s, b_s, metodo_s, val_s, et_s, cota_s = s
                self.segs_text.insert(tk.END, f"Segmento {idx}: [{a_s:.6f}, {b_s:.6f}]\n")
                self.segs_text.insert(tk.END, f"Metodo: {metodo_s}\n")
                self.segs_text.insert(tk.END, f"I ≈ {val_s:.10f}\n")
                if et_s is not None:
                    self.segs_text.insert(tk.END, f"|Et| ≤ {et_s:.3E}\n")
                else:
                    self.segs_text.insert(tk.END, f"|Et| ≤ No disponible\n")
                if cota_s is not None:
                    self.segs_text.insert(tk.END, f"Cota: {cota_s:.3E}\n\n")
                else:
                    self.segs_text.insert(tk.END, f"Cota: No disponible\n\n")

            self.result_text.delete('1.0', tk.END)
            if any_cota_missing:
                self.result_text.insert(tk.END, f"INTEGRAL TOTAL: {total:.10f}\nCOTA ERROR: No disponible\n")
            else:
                self.result_text.insert(tk.END, f"INTEGRAL TOTAL: {total:.10f}\nCOTA ERROR: {total_cota:.6E}\n")

            # Guardar para graficar
            self.xs = xs
            self.ys = ys
            self.segmentos = segmentos
            self.total = total

            # Auto-graficar después de calcular
            try:
                self.graficar()
            except Exception:
                pass

        except Exception as e:
            messagebox.showerror('Error', str(e))

    def graficar(self):
        if not hasattr(self, 'xs'):
            messagebox.showinfo('Info', 'Primero calcule usando el botón "Calcular"')
            return

        self.ax.clear()
        xs = self.xs
        ys = self.ys
        # Linea de conexión
        self.ax.plot(xs, ys, '-o', color='black', label=f"f(x)")

        # Dibujar segmentos con relleno y colores por método
        for s in self.segmentos:
            # segmentos: (idx, a, b, metodo, val, Et, cota)
            _, a_s, b_s, metodo_s, val_s, et_s, cota_s = s
            mask = (xs >= a_s - 1e-12) & (xs <= b_s + 1e-12)
            xp = xs[mask]
            yp = ys[mask]
            if metodo_s.lower().startswith('simpson 1'):
                color = 'orange'
            elif metodo_s.lower().startswith('simpson 3'):
                color = 'purple'
            else:
                color = 'green'

            if len(xp) >= 3:
                # Ajuste polinómico para rellenar suavemente
                coef = np.polyfit(xp, yp, min(2, len(xp)-1))
                poly = np.poly1d(coef)
                xplot = np.linspace(a_s, b_s, 200)
                self.ax.fill_between(xplot, poly(xplot), color=color, alpha=0.4, edgecolor='k')
                self.ax.plot(xplot, poly(xplot), color=color)
            else:
                # region con dos puntos: trapecio area
                xplot = np.array([a_s, b_s])
                yplot = np.interp(xplot, xs, ys)
                self.ax.fill_between(xplot, yplot, color=color, alpha=0.4, edgecolor='k')

        # Mejorar leyenda: crear proxies
        from matplotlib.patches import Patch
        proxies = [Patch(facecolor='black', label='Datos (x_i, f(x_i))'),
                   Patch(facecolor='green', label='Trapecio'),
                   Patch(facecolor='orange', label='Simpson 1/3'),
                   Patch(facecolor='purple', label='Simpson 3/8')]
        self.ax.legend(handles=proxies, loc='upper right')

        self.ax.set_xlabel('x')
        self.ax.set_ylabel('f(x)')
        self.ax.grid(True)
        self.canvas.draw()
