"""
Formulario para Regla del Punto Medio.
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

from backend.integracion import punto_medio_compuesto, calcular_cota_error_punto_medio
from backend.utils import parse_function, validar_entradas, get_sympy_expression


class FormularioPuntoMedio(tk.Toplevel):
    """Formulario para Regla del Punto Medio."""
    
    def __init__(self, parent):
        super().__init__(parent)
        
        self.title("Regla del Punto Medio")
        self.geometry("1400x800")
        self.configure(bg='#f5f5f5')
        
        self.transient(parent)
        self.grab_set()
        
        self.crear_widgets()
        
    def crear_widgets(self):
        """Crea widgets."""
        main_container = ttk.Frame(self)
        main_container.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Título principal centrado
        lbl_titulo = ttk.Label(main_container, text="Regla del Punto Medio", font=('Segoe UI', 18, 'bold'))
        lbl_titulo.pack(pady=(10, 20))
        
        # Contenedor horizontal para dividir inputs/resultados y gráfica
        content_frame = ttk.Frame(main_container)
        content_frame.pack(fill='both', expand=True)
        
        # COLUMNA IZQUIERDA: Inputs y Resultados
        frame_izq = ttk.Frame(content_frame)
        frame_izq.pack(side='left', fill='y', padx=(0, 20), anchor='n')
        
        # INPUTS
        # Función
        frame_func = ttk.Frame(frame_izq)
        frame_func.pack(fill='x', pady=5)
        ttk.Label(frame_func, text="Función:", width=10).pack(side='left')
        self.txt_funcion = ttk.Entry(frame_func, width=30, font=('Consolas', 10))
        self.txt_funcion.pack(side='left', padx=5)
        self.txt_funcion.insert(0, "3*cos(9*x-2)")
        
        # Límites
        frame_lims = ttk.Frame(frame_izq)
        frame_lims.pack(fill='x', pady=5)
        
        ttk.Label(frame_lims, text="Límite a:", width=10).pack(side='left')
        self.txt_a = ttk.Entry(frame_lims, width=10)
        self.txt_a.pack(side='left', padx=5)
        self.txt_a.insert(0, "0")
        
        ttk.Label(frame_lims, text="Límite b:", width=10).pack(side='left', padx=(15, 0))
        self.txt_b = ttk.Entry(frame_lims, width=10)
        self.txt_b.pack(side='left', padx=5)
        self.txt_b.insert(0, "2")
        
        # Segmentos
        frame_n = ttk.Frame(frame_izq)
        frame_n.pack(fill='x', pady=5)
        ttk.Label(frame_n, text="Segmentos (n):", width=15).pack(side='left')
        self.txt_n = ttk.Entry(frame_n, width=10)
        self.txt_n.pack(side='left', padx=5)
        self.txt_n.insert(0, "4")
        
        # Botones
        frame_botones = ttk.Frame(frame_izq)
        frame_botones.pack(pady=20, fill='x')
        
        ttk.Button(frame_botones, text="Calcular", command=self.calcular).pack(side='left', padx=5, expand=True, fill='x')
        ttk.Button(frame_botones, text="Graficar", command=self.graficar_manual).pack(side='left', padx=5, expand=True, fill='x')
        ttk.Button(frame_botones, text="Cerrar", command=self.destroy).pack(side='left', padx=5, expand=True, fill='x')
        
        # RESULTADOS
        frame_res = ttk.LabelFrame(frame_izq, text="Resultados", padding=10)
        frame_res.pack(fill='both', expand=True, pady=(10, 0))
        
        self.lbl_resultado = ttk.Label(
            frame_res,
            text="I ≈ ...",
            font=('Segoe UI', 12),
            foreground='#000'
        )
        self.lbl_resultado.pack(anchor='w', pady=(0, 15))
        
        self.lbl_detalles = ttk.Label(
            frame_res,
            text="Valor exacto: ...\nError real: ...\n\nCota del error:\n|E_M| ≤ ...",
            font=('Segoe UI', 10),
            justify='left'
        )
        self.lbl_detalles.pack(anchor='w')
        
        # COLUMNA DERECHA: Gráfica
        frame_der = ttk.Frame(content_frame)
        frame_der.pack(side='right', fill='both', expand=True)
        
        lbl_grafica = ttk.Label(frame_der, text="Gráfica", font=('Segoe UI', 14, 'bold'))
        lbl_grafica.pack(pady=(0, 5))
        
        self.lbl_titulo_grafica = ttk.Label(frame_der, text="Regla del Punto Medio", font=('Segoe UI', 11, 'bold'))
        self.lbl_titulo_grafica.pack(pady=(0, 10))
        
        self.figura = Figure(figsize=(8, 5), dpi=100)
        self.ax = self.figura.add_subplot(111)
        self.ax.grid(True, alpha=0.3)
        
        self.canvas = FigureCanvasTkAgg(self.figura, master=frame_der)
        self.canvas.get_tk_widget().pack(fill='both', expand=True)
        
    def calcular(self):
        """Calcula Punto Medio Compuesto."""
        funcion_str = self.txt_funcion.get()
        valido, mensaje = validar_entradas(self.txt_a.get(), self.txt_b.get(), self.txt_n.get())
        
        if not valido:
            messagebox.showerror("Error", mensaje)
            return
        
        try:
            a = float(self.txt_a.get())
            b = float(self.txt_b.get())
            n = int(self.txt_n.get())
            
            if a >= b:
                messagebox.showerror("Error", "El límite inferior debe ser menor que el superior")
                return
            
            if n < 1:
                messagebox.showerror("Error", "El número de segmentos debe ser mayor que 0")
                return
            
            # Calcular con punto medio compuesto
            resultado = punto_medio_compuesto(funcion_str, a, b, n)
            h = (b - a) / n
            
            # Calcular integral exacta y errores
            integral_exacta = None
            error_real = None
            cota_error = None
            
            try:
                x = sp.Symbol('x')
                expr = get_sympy_expression(funcion_str)
                primitiva = sp.integrate(expr, x)

                # Evaluar integral definida: F(b) - F(a)
                # Usar sustitución directa cuando sea posible; si da NaN/inf, usar límites (improper integrals)
                try:
                    val_b_sym = primitiva.subs(x, b)
                    val_a_sym = primitiva.subs(x, a)
                    val_b = float(val_b_sym.evalf())
                    val_a = float(val_a_sym.evalf())

                    if not np.isfinite(val_b) or not np.isfinite(val_a):
                        raise ValueError('Substitución produjo valor no finito')
                except Exception:
                    # Intentar evaluar como límite (dir appropriate)
                    try:
                        val_b = float(sp.limit(primitiva, x, b, dir='-').evalf())
                    except Exception:
                        val_b = float('nan')

                    try:
                        val_a = float(sp.limit(primitiva, x, a, dir='+').evalf())
                    except Exception:
                        val_a = float('nan')

                if np.isfinite(val_b) and np.isfinite(val_a):
                    integral_exacta = val_b - val_a
                    error_real = abs(integral_exacta - resultado)
                else:
                    integral_exacta = None
                    error_real = None

            except Exception:
                integral_exacta = None
                error_real = None
            
            # Calcular cota de error usando la nueva función del backend
            try:
                cota_error = calcular_cota_error_punto_medio(funcion_str, a, b, n)
            except:
                cota_error = None
            
            # Actualizar UI
            self.lbl_resultado.config(text=f"I ≈ {resultado:.10f}")
            self.lbl_titulo_grafica.config(text=f"Regla del Punto Medio - n = {n} segmentos (Área ≈ {resultado:.6f})")
            
            detalles = ""
            if integral_exacta is not None:
                detalles += f"Valor exacto: {integral_exacta:.10f}\n"
                detalles += f"Error real: {error_real:.6E}\n\n"
            else:
                detalles += "Valor exacto: No disponible\nError real: No disponible\n\n"
                
            if cota_error is not None:
                detalles += "Cota del error:\n"
                detalles += f"|E_M| ≤ {cota_error:.6E}"
            else:
                detalles += "Cota del error:\nNo disponible"
                
            self.lbl_detalles.config(text=detalles)
            
            # Graficar
            self.graficar(funcion_str, a, b, n, resultado)
            
        except Exception as e:
            messagebox.showerror("Error", str(e), parent=self)
            
    def graficar_manual(self):
        self.calcular()
        
    def graficar(self, funcion_str, a, b, n, integral):
        """Grafica rectángulos del punto medio."""
        try:
            f = parse_function(funcion_str)
            h = (b - a) / n
            
            # Rango de graficación
            rango_extra = abs(b - a) * 0.1
            x_min = a - rango_extra
            x_max = b + rango_extra
            
            x = np.linspace(x_min, x_max, 500)
            y = np.array([f(xi) for xi in x])
            
            self.ax.clear()
            
            # Graficar función principal
            self.ax.plot(x, y, 'b-', linewidth=2.5, label=f'f(x) = {funcion_str}', zorder=2)
            
            # Área real bajo la curva (fill_between)
            x_fill = np.linspace(a, b, 200)
            y_fill = np.array([f(xi) for xi in x_fill])
            self.ax.fill_between(x_fill, 0, y_fill, alpha=0.15, color='blue', label='Área real', zorder=1)
            
            # Dibujar rectángulos del punto medio
            for i in range(n):
                xi = a + i * h
                xi_next = a + (i + 1) * h
                mid = (xi + xi_next) / 2
                height = f(mid)
                
                # Rectángulo
                rect_x = [xi, xi_next, xi_next, xi, xi]
                rect_y = [0, 0, height, height, 0]
                
                if i == 0:
                    self.ax.fill(rect_x, rect_y, color='orange', alpha=0.3, edgecolor='orange', linewidth=1.5, label='Rectángulos', zorder=2)
                else:
                    self.ax.fill(rect_x, rect_y, color='orange', alpha=0.3, edgecolor='orange', linewidth=1.5, zorder=2)
                
                # Marcar punto medio con círculo rojo
                self.ax.plot(mid, height, 'o', color='red', markersize=5, zorder=3)
                
                # Línea vertical punteada en punto medio
                self.ax.axvline(mid, color='red', linestyle=':', alpha=0.3, linewidth=1, zorder=0)
            
            # Líneas verticales en límites
            self.ax.axvline(a, color='green', linestyle='--', linewidth=2, label=f'a = {a}', zorder=1)
            self.ax.axvline(b, color='darkgreen', linestyle='--', linewidth=2, label=f'b = {b}', zorder=1)
            
            # Línea base horizontal
            self.ax.axhline(0, color='k', linestyle='-', linewidth=0.8, zorder=1)
            
            # Grid
            self.ax.minorticks_on()
            self.ax.grid(True, which='major', alpha=0.6, linestyle='-')
            self.ax.grid(True, which='minor', alpha=0.2, linestyle=':')
            
            self.ax.set_xlabel('x', fontweight='bold')
            self.ax.set_ylabel('f(x)', fontweight='bold')
            
            # Leyenda con mejor estilo
            self.ax.legend(loc='upper right', fancybox=True, shadow=True, framealpha=0.95, edgecolor='gray', fontsize=9)
            
            self.canvas.draw()
            
        except Exception as e:
            pass
