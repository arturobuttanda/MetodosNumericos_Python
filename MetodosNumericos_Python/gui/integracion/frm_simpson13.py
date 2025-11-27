"""
Formulario para Regla de Simpson 1/3 Simple.
"""

import tkinter as tk
from tkinter import ttk, messagebox
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

import matplotlib
matplotlib.use('TkAgg')
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import numpy as np
import sympy as sp

from backend.utils import parse_function, validar_entradas, get_sympy_expression


class FormularioSimpson13(tk.Toplevel):
    """Formulario para Regla de Simpson 1/3 Simple."""
    
    def __init__(self, parent):
        super().__init__(parent)
        
        self.title("Regla de Simpson 1/3")
        self.geometry("1100x700")
        self.configure(bg='#f5f5f5')
        
        self.transient(parent)
        self.grab_set()
        
        self.var_modo = tk.StringVar(value="funcion")
        
        self.crear_widgets()
        self.cambiar_modo()  # Inicializar estado
        
    def crear_widgets(self):
        """Crea widgets."""
        main_container = tk.Frame(self, bg='#f5f5f5')
        main_container.pack(fill='both', expand=True, padx=15, pady=15)
        
        # COLUMNA IZQUIERDA: Inputs
        frame_izq = tk.Frame(main_container, bg='#f5f5f5')
        frame_izq.pack(side='left', fill='y', padx=(0, 15))
        
        # Título
        tk.Label(
            frame_izq,
            text="Regla Simpson 1/3",
            font=('Segoe UI', 16, 'bold'),
            bg='#f5f5f5'
        ).pack(pady=(0, 15))
        
        # Modo de Entrada
        frame_modo = tk.LabelFrame(frame_izq, text="Modo de Entrada", bg='#f5f5f5', font=('Segoe UI', 9, 'bold'))
        frame_modo.pack(fill='x', pady=(0, 10), ipady=5)
        
        tk.Radiobutton(
            frame_modo, text="Función", variable=self.var_modo, value="funcion",
            command=self.cambiar_modo, bg='#f5f5f5'
        ).pack(side='left', padx=10)
        
        tk.Radiobutton(
            frame_modo, text="Puntos Evaluados", variable=self.var_modo, value="puntos",
            command=self.cambiar_modo, bg='#f5f5f5'
        ).pack(side='left', padx=10)
        
        # Entrada por Función
        self.frame_funcion = tk.LabelFrame(frame_izq, text="Entrada por Función", bg='#f5f5f5', font=('Segoe UI', 9, 'bold'))
        self.frame_funcion.pack(fill='x', pady=(0, 10), ipady=5)
        
        tk.Label(self.frame_funcion, text="Función:", bg='#f5f5f5').grid(row=0, column=0, padx=5, pady=5, sticky='e')
        self.txt_funcion = tk.Entry(self.frame_funcion, width=30)
        self.txt_funcion.grid(row=0, column=1, columnspan=3, padx=5, pady=5, sticky='w')
        self.txt_funcion.insert(0, "x**2+x**2")
        
        tk.Label(self.frame_funcion, text="Límite a:", bg='#f5f5f5').grid(row=1, column=0, padx=5, pady=5, sticky='e')
        self.txt_a = tk.Entry(self.frame_funcion, width=8)
        self.txt_a.grid(row=1, column=1, padx=5, pady=5, sticky='w')
        self.txt_a.insert(0, "0")
        
        tk.Label(self.frame_funcion, text="Límite b:", bg='#f5f5f5').grid(row=1, column=2, padx=5, pady=5, sticky='e')
        self.txt_b = tk.Entry(self.frame_funcion, width=8)
        self.txt_b.grid(row=1, column=3, padx=5, pady=5, sticky='w')
        self.txt_b.insert(0, "2")
        
        # Entrada por Puntos Evaluados
        self.frame_puntos = tk.LabelFrame(frame_izq, text="Entrada por Puntos Evaluados", bg='#f5f5f5', font=('Segoe UI', 9, 'bold'))
        self.frame_puntos.pack(fill='x', pady=(0, 10), ipady=5)
        
        self.entries_x = []
        self.entries_fx = []
        
        for i in range(3):
            tk.Label(self.frame_puntos, text=f"x{i}:", bg='#f5f5f5').grid(row=i, column=0, padx=5, pady=2)
            entry_x = tk.Entry(self.frame_puntos, width=8)
            entry_x.grid(row=i, column=1, padx=5, pady=2)
            entry_x.insert(0, "0")
            self.entries_x.append(entry_x)
            
            tk.Label(self.frame_puntos, text=f"f(x{i}):", bg='#f5f5f5').grid(row=i, column=2, padx=5, pady=2)
            entry_fx = tk.Entry(self.frame_puntos, width=8)
            entry_fx.grid(row=i, column=3, padx=5, pady=2)
            entry_fx.insert(0, "0")
            self.entries_fx.append(entry_fx)
            
        # Puntos Generados
        frame_generados = tk.LabelFrame(frame_izq, text="Puntos Generados", bg='#f5f5f5', font=('Segoe UI', 9, 'bold'))
        frame_generados.pack(fill='x', pady=(0, 10))
        
        self.lbl_puntos = tk.Label(
            frame_generados,
            text="x₀ = ...\nx₁ = ...\nx₂ = ...",
            bg='#f5f5f5',
            justify='left',
            font=('Consolas', 9),
            fg='blue'
        )
        self.lbl_puntos.pack(fill='x', padx=10, pady=5)
        
        # Botones
        frame_botones = tk.Frame(frame_izq, bg='#f5f5f5')
        frame_botones.pack(pady=(0, 15))
        
        tk.Button(frame_botones, text="Calcular", command=self.calcular, width=10).grid(row=0, column=0, padx=5)
        tk.Button(frame_botones, text="Graficar", command=self.graficar_manual, width=10).grid(row=0, column=1, padx=5)
        tk.Button(frame_botones, text="Cerrar", command=self.destroy, width=10).grid(row=0, column=2, padx=5)
        
        # Resultados
        frame_res = tk.LabelFrame(frame_izq, text="Resultados", bg='#f5f5f5', font=('Segoe UI', 9, 'bold'))
        frame_res.pack(fill='x', pady=(0, 10))
        
        self.lbl_resultado = tk.Label(
            frame_res,
            text="I ≈ ...\nEt ≤ ...",
            bg='#f5f5f5',
            justify='left',
            font=('Segoe UI', 10)
        )
        self.lbl_resultado.pack(fill='x', padx=10, pady=10)
        
        # COLUMNA DERECHA: Gráfica
        frame_der = tk.Frame(main_container, bg='#f5f5f5')
        frame_der.pack(side='right', fill='both', expand=True)
        
        tk.Label(frame_der, text="Gráfica", font=('Segoe UI', 14, 'bold'), bg='#f5f5f5').pack()
        tk.Label(frame_der, text="Regla de Simpson 1/3 - Integración Numérica", font=('Segoe UI', 10), bg='#f5f5f5').pack(pady=(0, 10))
        
        self.figura = Figure(figsize=(6, 5), dpi=90)
        self.ax = self.figura.add_subplot(111)
        self.ax.grid(True, alpha=0.3)
        
        self.canvas = FigureCanvasTkAgg(self.figura, master=frame_der)
        self.canvas.get_tk_widget().pack(fill='both', expand=True)
        
    def cambiar_modo(self):
        """Habilita/deshabilita inputs según el modo."""
        modo = self.var_modo.get()
        
        # Helper para habilitar/deshabilitar widgets en un frame
        def set_state(widget, state):
            try:
                widget.configure(state=state)
            except:
                pass
            for child in widget.winfo_children():
                set_state(child, state)
        
        if modo == "funcion":
            set_state(self.frame_funcion, 'normal')
            set_state(self.frame_puntos, 'disabled')
        else:
            set_state(self.frame_funcion, 'disabled')
            set_state(self.frame_puntos, 'normal')
            
    def calcular(self):
        """Realiza el cálculo."""
        modo = self.var_modo.get()
        
        try:
            x_vals = []
            y_vals = []
            funcion_str = ""
            
            if modo == "funcion":
                funcion_str = self.txt_funcion.get()
                a = float(self.txt_a.get())
                b = float(self.txt_b.get())
                
                h = (b - a) / 2
                x_vals = [a, a + h, b]
                
                # Parsear función
                f = parse_function(funcion_str)
                y_vals = [f(xi) for xi in x_vals]
                
            else:
                # Modo puntos
                for i in range(3):
                    x_vals.append(float(self.entries_x[i].get()))
                    y_vals.append(float(self.entries_fx[i].get()))
                
                # Validar equidistancia
                h1 = x_vals[1] - x_vals[0]
                h2 = x_vals[2] - x_vals[1]
                if abs(h1 - h2) > 1e-9:
                    messagebox.showwarning("Advertencia", "Los puntos no parecen ser equidistantes.\nEl resultado podría ser incorrecto.")
                h = h1
                funcion_str = "Puntos Evaluados"
            
            # Cálculo Simpson 1/3: (h/3) * (y0 + 4y1 + y2)
            integral = (h / 3) * (y_vals[0] + 4 * y_vals[1] + y_vals[2])
            
            # Error teórico (solo si tenemos función)
            error_teorico = 0.0
            if modo == "funcion":
                try:
                    # Intentar calcular derivada 4ta
                    x_sym = sp.Symbol('x')
                    expr = get_sympy_expression(funcion_str)
                    d4 = sp.diff(expr, x_sym, 4)
                    
                    # Evaluar d4 en el intervalo para encontrar máximo (aproximado)
                    # Usamos valor absoluto máximo en los 3 puntos
                    vals_d4 = [abs(float(d4.subs(x_sym, xi))) for xi in x_vals]
                    max_d4 = max(vals_d4)
                    
                    # Et = -(b-a)^5 / 2880 * f''''(xi)
                    # Usamos valor absoluto para cota superior
                    error_teorico = ((x_vals[2] - x_vals[0])**5 / 2880) * max_d4
                except:
                    error_teorico = 0.0
            
            # Actualizar UI
            
            # Puntos generados
            texto_puntos = ""
            for i in range(3):
                texto_puntos += f"x{i} = {x_vals[i]:.6f} → f(x{i}) = {y_vals[i]:.6f}\n"
            self.lbl_puntos.config(text=texto_puntos.strip())
            
            # Resultados
            self.lbl_resultado.config(
                text=f"I ≈ {integral:.10f}\nEt ≤ {error_teorico:.6E}"
            )
            
            # Graficar
            self.graficar(x_vals, y_vals, funcion_str, integral)
            
        except Exception as e:
            messagebox.showerror("Error", str(e), parent=self)
            
    def graficar_manual(self):
        self.calcular()
        
    def graficar(self, x_vals, y_vals, label_func, integral):
        """Grafica la parábola de Simpson."""
        try:
            self.ax.clear()
            
            a, b = x_vals[0], x_vals[-1]
            mid = x_vals[1]
            
            # Rango gráfico
            margin = (b - a) * 0.2 if b != a else 1.0
            x_plot = np.linspace(a - margin, b + margin, 200)
            
            # 1. Graficar función real si existe
            if self.var_modo.get() == "funcion":
                try:
                    f = parse_function(label_func)
                    y_real = [f(xi) for xi in x_plot]
                    self.ax.plot(x_plot, y_real, 'b-', linewidth=2, label=f'f(x) = {label_func}')
                    
                    # Área real (azul claro)
                    x_area = np.linspace(a, b, 100)
                    y_area = [f(xi) for xi in x_area]
                    self.ax.fill_between(x_area, 0, y_area, color='blue', alpha=0.15, label='Área real')
                except:
                    pass
            
            # 2. Graficar Parábola de Simpson (Interpolación de Lagrange de orden 2)
            # Pasa por (x0, y0), (x1, y1), (x2, y2)
            poly = np.polyfit(x_vals, y_vals, 2)
            p = np.poly1d(poly)
            
            y_poly = p(x_plot)
            
            # Área de Simpson (naranja)
            x_simp = np.linspace(a, b, 100)
            y_simp = p(x_simp)
            
            # Línea de la parábola
            self.ax.plot(x_simp, y_simp, color='orange', linewidth=2, label=f'Simpson 1/3 (Área ≈ {integral:.4f})')
            
            # Relleno naranja
            self.ax.fill_between(x_simp, 0, y_simp, color='orange', alpha=0.3)
            
            # Líneas verticales
            self.ax.axvline(a, color='red', linestyle='--', linewidth=1.5, label=f'a = {a}')
            self.ax.axvline(b, color='red', linestyle='--', linewidth=1.5, label=f'b = {b}')
            self.ax.axvline(mid, color='green', linestyle=':', linewidth=1.5, label='Punto medio')
            
            # Puntos
            self.ax.plot([a, b], [y_vals[0], y_vals[2]], 'ro', markersize=6, zorder=5)
            self.ax.plot([mid], [y_vals[1]], 'go', markersize=6, zorder=5)
            
            self.ax.axhline(0, color='black', linewidth=0.8)
            
            self.ax.set_xlabel('x', fontweight='bold')
            self.ax.set_ylabel('f(x)', fontweight='bold')
            self.ax.legend(loc='upper right', fontsize=9, framealpha=0.9)
            self.ax.grid(True, alpha=0.3, linestyle='--', linewidth=0.5)
            
            self.canvas.draw()
            
        except Exception as e:
            print(e)
