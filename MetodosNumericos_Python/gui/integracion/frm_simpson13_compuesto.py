"""
Formulario para Simpson 1/3 Compuesto.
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

from backend.integracion import simpson_13_compuesto
from backend.utils import parse_function, validar_entradas, get_sympy_expression


class FormularioSimpson13Compuesto(tk.Toplevel):
    """Formulario para Simpson 1/3 Compuesto."""
    
    def __init__(self, parent):
        super().__init__(parent)
        
        self.title("Simpson 1/3 Compuesto")
        self.geometry("1400x800")
        self.configure(bg='#f5f5f5')
        
        self.transient(parent)
        self.grab_set()
        
        self.crear_widgets()
        
    def crear_widgets(self):
        """Crea widgets."""
        main_container = ttk.Frame(self)
        main_container.pack(fill='both', expand=True, padx=10, pady=10)
        
        # INPUTS
        frame_izq = ttk.LabelFrame(main_container, text="Parámetros", padding=15)
        frame_izq.pack(side='left', fill='y', padx=(0, 10))
        
        ttk.Label(frame_izq, text="Simpson 1/3 Compuesto", font=('Segoe UI', 13, 'bold')).pack(pady=(0, 20))
        
        ttk.Label(frame_izq, text="Función f(x):", font=('Segoe UI', 10)).pack(anchor='w', pady=(10, 5))
        self.txt_funcion = ttk.Entry(frame_izq, width=40, font=('Consolas', 10))
        self.txt_funcion.pack(pady=5)
        self.txt_funcion.insert(0, "x**3")
        
        ttk.Label(frame_izq, text="Límite inferior (a):", font=('Segoe UI', 10)).pack(anchor='w', pady=(10, 5))
        self.txt_a = ttk.Entry(frame_izq, width=25, font=('Consolas', 10))
        self.txt_a.pack(pady=5)
        self.txt_a.insert(0, "0")
        
        ttk.Label(frame_izq, text="Límite superior (b):", font=('Segoe UI', 10)).pack(anchor='w', pady=(10, 5))
        self.txt_b = ttk.Entry(frame_izq, width=25, font=('Consolas', 10))
        self.txt_b.pack(pady=5)
        self.txt_b.insert(0, "2")
        
        ttk.Label(frame_izq, text="Número de segmentos (n):", font=('Segoe UI', 10)).pack(anchor='w', pady=(10, 5))
        self.txt_n = ttk.Entry(frame_izq, width=25, font=('Consolas', 10))
        self.txt_n.pack(pady=5)
        self.txt_n.insert(0, "4")
        
        # Información
        info_label = ttk.Label(
            frame_izq,
            text="Nota: n debe ser PAR\n\nFórmula:\nI ≈ (h/3)[f(x₀) + 4Σf(xᵢ₋ₒdd) +\n         2Σf(xᵢ₋ₑᵥₑₙ) + f(xₙ)]",
            font=('Consolas', 9),
            foreground='#555',
            justify='left'
        )
        info_label.pack(pady=15)
        
        # Botones
        frame_botones = ttk.Frame(frame_izq)
        frame_botones.pack(pady=20)
        
        ttk.Button(frame_botones, text="▶ Calcular", command=self.calcular, width=18).grid(row=0, column=0, pady=5)
        ttk.Button(frame_botones, text="📊 Graficar", command=self.graficar_manual, width=18).grid(row=1, column=0, pady=5)
        ttk.Button(frame_botones, text="✕ Cerrar", command=self.destroy, width=18).grid(row=2, column=0, pady=5)
        
        # RESULTADOS
        frame_der = ttk.Frame(main_container)
        frame_der.pack(side='right', fill='both', expand=True)
        
        # Resultado text
        frame_resultado = ttk.LabelFrame(frame_der, text="Resultados", padding=10)
        frame_resultado.pack(fill='both', expand=False, pady=(0, 10))
        
        # Usar Text widget para resultados multilínea
        scrollbar_texto = ttk.Scrollbar(frame_resultado)
        scrollbar_texto.pack(side='right', fill='y')
        
        self.txt_resultado = tk.Text(
            frame_resultado,
            height=10,
            width=60,
            font=('Consolas', 9),
            yscrollcommand=scrollbar_texto.set,
            wrap='word'
        )
        scrollbar_texto.config(command=self.txt_resultado.yview)
        self.txt_resultado.pack(fill='both', expand=True)
        self.txt_resultado.insert('1.0', "Ejecute el cálculo para ver resultados")
        self.txt_resultado.config(state='disabled')
        
        # Gráfica
        frame_grafica = ttk.LabelFrame(frame_der, text="Visualización", padding=10)
        frame_grafica.pack(fill='both', expand=True)
        
        self.figura = Figure(figsize=(8, 5), dpi=100)
        self.ax = self.figura.add_subplot(111)
        self.ax.grid(True, alpha=0.3)
        
        self.canvas = FigureCanvasTkAgg(self.figura, master=frame_grafica)
        self.canvas.get_tk_widget().pack(fill='both', expand=True)
        
    def calcular(self):
        """Calcula Simpson 1/3 Compuesto."""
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
            
            if n < 2:
                messagebox.showerror("Error", "El número de segmentos debe ser al menos 2")
                return
            
            # Simpson 1/3 requiere n par (el backend ajusta automáticamente)
            if n % 2 != 0:
                n += 1
                self.txt_n.delete(0, 'end')
                self.txt_n.insert(0, str(n))
                messagebox.showinfo("Ajuste", f"n se ajustó a {n} (debe ser par)")
            
            # Calcular con Simpson 1/3 compuesto
            resultado = simpson_13_compuesto(funcion_str, a, b, n)
            h = (b - a) / n
            
            # Intentar calcular integral exacta con sympy
            texto_resultado = f"Regla de Simpson 1/3 Compuesto\n\n"
            texto_resultado += f"f(x) = {funcion_str}\n"
            texto_resultado += f"Intervalo: [{a}, {b}]\n"
            texto_resultado += f"Segmentos (n): {n}\n"
            texto_resultado += f"Ancho (h): {h:.6f}\n\n"
            texto_resultado += "="*50 + "\n"
            texto_resultado += "RESULTADOS\n"
            texto_resultado += "="*50 + "\n\n"
            texto_resultado += f"I (Simpson 1/3 Comp.) ≈ {resultado:.10f}\n"
            
            try:
                x = sp.Symbol('x')
                expr = get_sympy_expression(funcion_str)
                primitiva = sp.integrate(expr, x)
                
                # Evaluar integral definida: F(b) - F(a)
                val_b = float(primitiva.subs(x, b).evalf())
                val_a = float(primitiva.subs(x, a).evalf())
                integral_exacta = val_b - val_a
                
                error_real = abs(integral_exacta - resultado)
                
                texto_resultado += f"I (Exacta)             = {integral_exacta:.10f}\n"
                texto_resultado += f"Error Real             = {error_real:.6e}\n"
                
                # Calcular Cota de Error Teórico
                # Et <= (b-a) * h^4 / 180 * max|f''''(x)|
                try:
                    d4 = sp.diff(expr, x, 4)
                    f4_func = sp.lambdify(x, d4, 'numpy')
                    
                    # Evaluar en muchos puntos para estimar el máximo
                    x_eval = np.linspace(a, b, max(100, n*10))
                    y_eval = np.abs(f4_func(x_eval))
                    max_f4 = np.max(y_eval)
                    
                    cota_error = ((b - a) * h**4 / 180) * max_f4
                    texto_resultado += f"Cota Error (Teórica)   ≤ {cota_error:.6e}\n"
                except:
                    pass
            except:
                texto_resultado += "\n(No se pudo calcular la integral exacta)\n"
            
            # Mostrar resultados
            self.txt_resultado.config(state='normal')
            self.txt_resultado.delete('1.0', 'end')
            self.txt_resultado.insert('1.0', texto_resultado)
            self.txt_resultado.config(state='disabled')
            
            # Graficar automáticamente
            self.graficar(funcion_str, a, b, n, resultado)
            
        except Exception as e:
            messagebox.showerror("Error", str(e), parent=self)
    
    def graficar_manual(self):
        """Grafica sin calcular (botón graficar)."""
        try:
            funcion_str = self.txt_funcion.get()
            a = float(self.txt_a.get())
            b = float(self.txt_b.get())
            n = int(self.txt_n.get())
            resultado = simpson_13_compuesto(funcion_str, a, b, n)
            self.graficar(funcion_str, a, b, n, resultado)
        except Exception as e:
            messagebox.showerror("Error", str(e), parent=self)
    
    def graficar(self, funcion_str, a, b, n, integral):
        """Grafica la función con parábolas de Simpson."""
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
            
            # Graficar función
            self.ax.plot(x, y, 'b-', linewidth=2, label='f(x)')
            
            # Área bajo la curva (real)
            x_fill = np.linspace(a, b, 200)
            y_fill = np.array([f(xi) for xi in x_fill])
            self.ax.fill_between(x_fill, 0, y_fill, alpha=0.1, color='blue', label='Área real')
            
            # Dibujar las parábolas
            for i in range(0, n, 2):  # Cada 2 segmentos forma una parábola
                x0 = a + i * h
                x1 = a + (i + 1) * h
                x2 = a + (i + 2) * h
                
                # Graficar parábola que pasa por los 3 puntos
                x_parab = np.linspace(x0, x2, 50)
                # Interpolación de Lagrange para la parábola
                fx0, fx1, fx2 = f(x0), f(x1), f(x2)
                
                y_parab = []
                for x_val in x_parab:
                    # Lagrange polinomio de grado 2
                    L0 = ((x_val - x1) * (x_val - x2)) / ((x0 - x1) * (x0 - x2))
                    L1 = ((x_val - x0) * (x_val - x2)) / ((x1 - x0) * (x1 - x2))
                    L2 = ((x_val - x0) * (x_val - x1)) / ((x2 - x0) * (x2 - x1))
                    y_parab.append(fx0 * L0 + fx1 * L1 + fx2 * L2)
                
                if i == 0:
                    self.ax.fill_between(x_parab, 0, y_parab, color='green', alpha=0.2, edgecolor='green', linewidth=1, label=f'{n//2} Parábolas')
                else:
                    self.ax.fill_between(x_parab, 0, y_parab, color='green', alpha=0.2, edgecolor='green', linewidth=1)
            
            # Marcar puntos de subdivisión
            for i in range(n + 1):
                xi = a + i * h
                fxi = f(xi)
                if i == 0 or i == n:
                    self.ax.plot(xi, fxi, 'ro', markersize=8)
                elif i % 2 == 1:  # Puntos impares (multiplicador 4)
                    self.ax.plot(xi, fxi, 'o', color='orange', markersize=7)
                else:  # Puntos pares intermedios (multiplicador 2)
                    self.ax.plot(xi, fxi, 'o', color='yellow', markersize=6)
            
            # Líneas verticales en límites
            self.ax.axvline(a, color='red', linestyle='--', linewidth=2, alpha=0.7, label=f'a = {a}')
            self.ax.axvline(b, color='darkred', linestyle='--', linewidth=2, alpha=0.7, label=f'b = {b}')
            
            self.ax.axhline(0, color='k', linestyle='-', linewidth=0.5)
            
            self.ax.set_xlabel('x')
            self.ax.set_ylabel('f(x)')
            self.ax.set_title(f'Simpson 1/3 Compuesto (n={n}) - Área ≈ {integral:.6f}', fontweight='bold')
            self.ax.legend(loc='upper right', fontsize=9)
            self.ax.grid(True, alpha=0.3)
            
            self.canvas.draw()
        except Exception as e:
            pass
