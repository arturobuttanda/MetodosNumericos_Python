"""
Formulario para Regla del Trapecio - Integración Numérica.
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

from backend.integracion import trapecio_simple
from backend.utils import parse_function, validar_entradas, get_sympy_expression


class FormularioTrapecio(tk.Toplevel):
    """Formulario para Regla del Trapecio."""
    
    def __init__(self, parent):
        super().__init__(parent)
        
        self.title("Regla del Trapecio")
        self.geometry("1100x650")
        self.configure(bg='white')
        
        self.transient(parent)
        self.grab_set()
        
        self.crear_widgets()
        
    def crear_widgets(self):
        """Crea widgets."""
        main_container = tk.Frame(self, bg='white')
        main_container.pack(fill='both', expand=True, padx=15, pady=15)
        
        # COLUMNA IZQUIERDA: Inputs y Resultados
        frame_izq = tk.Frame(main_container, bg='white')
        frame_izq.pack(side='left', fill='y', padx=(0, 15))
        
        # Título
        tk.Label(
            frame_izq,
            text="Regla del Trapecio",
            font=('Segoe UI', 18, 'bold'),
            bg='white'
        ).pack(pady=(0, 20))
        
        # Función
        tk.Label(frame_izq, text="Función:", font=('Segoe UI', 10), bg='white').pack(anchor='w')
        self.txt_funcion = tk.Entry(frame_izq, width=30, font=('Arial', 10))
        self.txt_funcion.pack(pady=(0, 10), fill='x')
        self.txt_funcion.insert(0, "3*x-18*np.cos(2*x-5)")
        
        # Frame para límites (a y b en la misma línea)
        frame_limites = tk.Frame(frame_izq, bg='white')
        frame_limites.pack(fill='x', pady=(0, 15))
        
        tk.Label(frame_limites, text="Límite a:", font=('Segoe UI', 10), bg='white').pack(side='left')
        self.txt_a = tk.Entry(frame_limites, width=8, font=('Arial', 10))
        self.txt_a.pack(side='left', padx=(5, 15))
        self.txt_a.insert(0, "0")
        
        tk.Label(frame_limites, text="Límite b:", font=('Segoe UI', 10), bg='white').pack(side='left')
        self.txt_b = tk.Entry(frame_limites, width=8, font=('Arial', 10))
        self.txt_b.pack(side='left', padx=(5, 0))
        self.txt_b.insert(0, "2")
        
        # Botones
        frame_botones = tk.Frame(frame_izq, bg='white')
        frame_botones.pack(pady=(0, 20))
        
        tk.Button(
            frame_botones,
            text="Calcular",
            command=self.calcular,
            width=10,
            font=('Segoe UI', 9)
        ).grid(row=0, column=0, padx=3)
        
        tk.Button(
            frame_botones,
            text="Graficar",
            command=self.graficar_manual,
            width=10,
            font=('Segoe UI', 9)
        ).grid(row=0, column=1, padx=3)
        
        tk.Button(
            frame_botones,
            text="Cerrar",
            command=self.destroy,
            width=10,
            font=('Segoe UI', 9)
        ).grid(row=0, column=2, padx=3)
        
        # Resultados
        tk.Label(
            frame_izq,
            text="Resultados",
            font=('Segoe UI', 12, 'bold'),
            bg='white'
        ).pack(anchor='w', pady=(0, 10))
        
        self.lbl_trapecio = tk.Label(
            frame_izq,
            text="I (Trapecio) ≈ ",
            font=('Arial', 10),
            bg='white',
            justify='left'
        )
        self.lbl_trapecio.pack(anchor='w', pady=2)
        
        self.lbl_exacta = tk.Label(
            frame_izq,
            text="I (Exacta) = ",
            font=('Arial', 10),
            bg='white',
            justify='left'
        )
        self.lbl_exacta.pack(anchor='w', pady=2)
        
        self.lbl_error = tk.Label(
            frame_izq,
            text="Error Real = |I_exacta - I_trapecio| = ",
            font=('Arial', 10),
            bg='white',
            justify='left'
        )
        self.lbl_error.pack(anchor='w', pady=2)
        
        # COLUMNA DERECHA: Gráfica
        frame_der = tk.Frame(main_container, bg='white')
        frame_der.pack(side='right', fill='both', expand=True)
        
        tk.Label(
            frame_der,
            text="Gráfica",
            font=('Segoe UI', 14, 'bold'),
            bg='white'
        ).pack(pady=(0, 5))
        
        tk.Label(
            frame_der,
            text="Regla del Trapecio - Integración Numérica",
            font=('Segoe UI', 10),
            bg='white'
        ).pack(pady=(0, 10))
        
        self.figura = Figure(figsize=(7, 5), dpi=90, facecolor='white')
        self.ax = self.figura.add_subplot(111)
        self.ax.grid(True, alpha=0.3, linestyle='--', linewidth=0.5)
        
        self.canvas = FigureCanvasTkAgg(self.figura, master=frame_der)
        self.canvas.get_tk_widget().pack(fill='both', expand=True)
        
    def calcular(self):
        """Calcula usando Regla del Trapecio."""
        funcion_str = self.txt_funcion.get()
        valido, mensaje = validar_entradas(self.txt_a.get(), self.txt_b.get())
        
        if not valido:
            messagebox.showerror("Error", mensaje, parent=self)
            return
        
        try:
            a = float(self.txt_a.get())
            b = float(self.txt_b.get())
            
            # Calcular integral por trapecio
            resultado_trapecio = trapecio_simple(funcion_str, a, b)
            
            # Intentar calcular integral exacta con sympy
            integral_exacta = None
            error_real = None
            
            try:
                x = sp.Symbol('x')
                expr = get_sympy_expression(funcion_str)
                primitiva = sp.integrate(expr, x)
                
                # Evaluar integral definida: F(b) - F(a)
                val_b = float(primitiva.subs(x, b).evalf())
                val_a = float(primitiva.subs(x, a).evalf())
                integral_exacta = val_b - val_a
                
                error_real = abs(integral_exacta - resultado_trapecio)

            except Exception as e:
                # print(f"Error calculando integral exacta: {e}") # Debug
                integral_exacta = None
                error_real = None
            
            # Actualizar labels
            self.lbl_trapecio.config(text=f"I (Trapecio) ≈ {resultado_trapecio:.10f}")
            
            if integral_exacta is not None:
                self.lbl_exacta.config(text=f"I (Exacta) = {integral_exacta:.10f}")
                self.lbl_error.config(text=f"Error Real = |I_exacta - I_trapecio|\n             = {error_real:.10E}")
            else:
                self.lbl_exacta.config(text="I (Exacta) = No se pudo calcular")
                self.lbl_error.config(text="Error Real = No disponible")
            
            # Graficar
            self.graficar(funcion_str, a, b, resultado_trapecio, integral_exacta)
            
        except Exception as e:
            messagebox.showerror("Error", str(e), parent=self)
    
    def graficar_manual(self):
        """Grafica sin calcular."""
        try:
            funcion_str = self.txt_funcion.get()
            a = float(self.txt_a.get())
            b = float(self.txt_b.get())
            resultado = trapecio_simple(funcion_str, a, b)
            self.graficar(funcion_str, a, b, resultado, None)
        except Exception as e:
            messagebox.showerror("Error", str(e), parent=self)
    
    def graficar(self, funcion_str, a, b, resultado_trapecio, integral_exacta):
        """Grafica la función con el trapecio."""
        try:
            f = parse_function(funcion_str)
            
            # Rango de graficación
            rango_extra = abs(b - a) * 0.2
            x_min = a - rango_extra
            x_max = b + rango_extra
            
            x = np.linspace(x_min, x_max, 500)
            y = np.array([f(xi) for xi in x])
            
            # Puntos del trapecio
            fa = f(a)
            fb = f(b)
            
            self.ax.clear()
            
            # Función
            self.ax.plot(x, y, 'b-', linewidth=2, label=f'f(x) = {funcion_str}')
            
            # Área real (relleno azul claro)
            x_fill = np.linspace(a, b, 200)
            y_fill = np.array([f(xi) for xi in x_fill])
            self.ax.fill_between(x_fill, 0, y_fill, alpha=0.2, color='blue', label='Área real')
            
            # Trapecio (en verde)
            x_trap = [a, a, b, b]
            y_trap = [0, fa, fb, 0]
            self.ax.fill(x_trap, y_trap, color='green', alpha=0.3, edgecolor='darkgreen', linewidth=2, label=f'Trapecio (Área ≈ {resultado_trapecio:.4f})')
            
            # Líneas verticales en a y b (rojas punteadas)
            self.ax.axvline(a, color='red', linestyle='--', linewidth=1.5, label=f'a = {a}')
            self.ax.axvline(b, color='red', linestyle='--', linewidth=1.5, label=f'b = {b}')
            
            # Puntos en a y b
            self.ax.plot([a, b], [fa, fb], 'ro', markersize=6)
            
            # Línea horizontal en y=0
            self.ax.axhline(0, color='black', linestyle='-', linewidth=0.8)
            
            self.ax.set_xlabel('x', fontsize=11)
            self.ax.set_ylabel('f(x)', fontsize=11)
            self.ax.legend(loc='upper right', fontsize=9, framealpha=0.9)
            self.ax.grid(True, alpha=0.3, linestyle='--', linewidth=0.5)
            
            self.canvas.draw()
            
        except Exception as e:
            pass
