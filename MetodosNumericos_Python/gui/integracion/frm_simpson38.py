"""
Formulario para Simpson Integrado (3/8) - Método Mixto.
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


class FormularioSimpson38(tk.Toplevel):
    """Formulario para Simpson Integrado (3/8)."""
    
    def __init__(self, parent):
        super().__init__(parent)
        
        self.title("Simpson Integrado Puntos Desiguales")
        self.geometry("1200x750")
        self.configure(bg='#f5f5f5')
        
        self.transient(parent)
        self.grab_set()
        
        self.var_modo = tk.StringVar(value="funcion")
        
        self.crear_widgets()
        self.cambiar_modo()
        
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
            text="Simpson Integrado (3/8)",
            font=('Segoe UI', 16, 'bold'),
            bg='#f5f5f5'
        ).pack(pady=(0, 15), anchor='w')
        
        # Modo de Entrada
        frame_modo = tk.LabelFrame(frame_izq, text="Modo de Entrada", bg='#f5f5f5', font=('Segoe UI', 9, 'bold'))
        frame_modo.pack(fill='x', pady=(0, 10), ipady=5)
        
        tk.Radiobutton(
            frame_modo, text="Función", variable=self.var_modo, value="funcion",
            command=self.cambiar_modo, bg='#f5f5f5'
        ).pack(side='left', padx=20)
        
        tk.Radiobutton(
            frame_modo, text="Valores f(x) dados", variable=self.var_modo, value="puntos",
            command=self.cambiar_modo, bg='#f5f5f5'
        ).pack(side='left', padx=20)
        
        # Entradas
        self.frame_entradas = tk.LabelFrame(frame_izq, text="Entradas", bg='#f5f5f5', font=('Segoe UI', 9, 'bold'))
        self.frame_entradas.pack(fill='x', pady=(0, 10), ipady=5)
        
        # Función
        tk.Label(self.frame_entradas, text="Función", bg='#f5f5f5').grid(row=0, column=0, padx=5, pady=5, sticky='w')
        self.txt_funcion = tk.Entry(self.frame_entradas, width=30)
        self.txt_funcion.grid(row=0, column=1, padx=5, pady=5, sticky='w')
        self.txt_funcion.insert(0, "sin(x)")
        
        # # Puntos
        tk.Label(self.frame_entradas, text="# Puntos", bg='#f5f5f5').grid(row=1, column=0, padx=5, pady=5, sticky='w')
        self.txt_n_puntos = tk.Entry(self.frame_entradas, width=10)
        self.txt_n_puntos.grid(row=1, column=1, padx=5, pady=5, sticky='w')
        self.txt_n_puntos.insert(0, "5")
        
        # Lista x
        tk.Label(self.frame_entradas, text="Lista x:", bg='#f5f5f5').grid(row=2, column=0, padx=5, pady=5, sticky='w')
        self.txt_lista_x = tk.Entry(self.frame_entradas, width=35)
        self.txt_lista_x.grid(row=2, column=1, padx=5, pady=5, sticky='w')
        self.txt_lista_x.insert(0, "0, 0.5, 1, 1.5, 2")
        
        # Lista f(x)
        tk.Label(self.frame_entradas, text="Lista f(x):", bg='#f5f5f5').grid(row=3, column=0, padx=5, pady=5, sticky='w')
        self.txt_lista_fx = tk.Entry(self.frame_entradas, width=35)
        self.txt_lista_fx.grid(row=3, column=1, padx=5, pady=5, sticky='w')
        
        # Botones
        frame_botones = tk.Frame(frame_izq, bg='#f5f5f5')
        frame_botones.pack(pady=(0, 15))
        
        tk.Button(frame_botones, text="Calcular", command=self.calcular, width=10, bg='white').grid(row=0, column=0, padx=5)
        tk.Button(frame_botones, text="Graficar", command=self.graficar_manual, width=10, bg='white').grid(row=0, column=1, padx=5)
        tk.Button(frame_botones, text="Cerrar", command=self.destroy, width=10, bg='white').grid(row=0, column=2, padx=5)
        
        # Evaluaciones
        frame_eval = tk.LabelFrame(frame_izq, text="Evaluaciones", bg='#f5f5f5', font=('Segoe UI', 9, 'bold'))
        frame_eval.pack(fill='both', expand=True, pady=(0, 10))
        
        self.txt_evaluaciones = tk.Text(frame_eval, height=6, width=40, font=('Consolas', 9))
        self.txt_evaluaciones.pack(fill='both', expand=True, padx=5, pady=5)
        
        # Subintegrales
        frame_sub = tk.LabelFrame(frame_izq, text="Subintegrales", bg='#f5f5f5', font=('Segoe UI', 9, 'bold'))
        frame_sub.pack(fill='both', expand=True, pady=(0, 10))
        
        self.txt_subintegrales = tk.Text(frame_sub, height=6, width=40, font=('Consolas', 9))
        self.txt_subintegrales.pack(fill='both', expand=True, padx=5, pady=5)
        
        # Totales
        frame_totales = tk.LabelFrame(frame_izq, text="Totales", bg='#f5f5f5', font=('Segoe UI', 9, 'bold'))
        frame_totales.pack(fill='x', pady=(0, 0))
        
        self.lbl_total = tk.Label(frame_totales, text="", bg='#f5f5f5', font=('Segoe UI', 10, 'bold'))
        self.lbl_total.pack(fill='x', padx=5, pady=5)
        
        # COLUMNA DERECHA: Gráfica
        frame_der = tk.Frame(main_container, bg='#f5f5f5')
        frame_der.pack(side='right', fill='both', expand=True)
        
        self.lbl_titulo_grafica = tk.Label(frame_der, text="Gráfica", font=('Segoe UI', 14, 'bold'), bg='#f5f5f5')
        self.lbl_titulo_grafica.pack()
        
        self.lbl_subtitulo_grafica = tk.Label(frame_der, text="Integración", font=('Segoe UI', 12, 'bold'), bg='#f5f5f5')
        self.lbl_subtitulo_grafica.pack(pady=(0, 10))
        
        self.figura = Figure(figsize=(6, 5), dpi=90)
        self.ax = self.figura.add_subplot(111)
        self.ax.grid(True, alpha=0.3)
        
        self.canvas = FigureCanvasTkAgg(self.figura, master=frame_der)
        self.canvas.get_tk_widget().pack(fill='both', expand=True)
        
    def cambiar_modo(self):
        """Habilita/deshabilita inputs según el modo."""
        modo = self.var_modo.get()
        if modo == "funcion":
            self.txt_funcion.config(state='normal')
            self.txt_lista_fx.config(state='disabled')
            self.txt_lista_x.config(state='normal') # Se usa para definir el rango/puntos
        else:
            self.txt_funcion.config(state='disabled')
            self.txt_lista_fx.config(state='normal')
            self.txt_lista_x.config(state='normal')
            
    def calcular(self):
        """Realiza el cálculo mixto."""
        try:
            modo = self.var_modo.get()
            
            # Obtener puntos x
            str_x = self.txt_lista_x.get()
            x_vals = [float(x.strip()) for x in str_x.split(',') if x.strip()]
            n = len(x_vals)
            
            if n < 2:
                raise ValueError("Se necesitan al menos 2 puntos.")
                
            # Obtener valores y (f(x))
            y_vals = []
            if modo == "funcion":
                funcion_str = self.txt_funcion.get()
                
                # Usar parse_function o sympy
                f = parse_function(funcion_str) # parse_function ya maneja la mayoría
                
                y_vals = [f(xi) for xi in x_vals]
                
                # Llenar campo de lista f(x)
                self.txt_lista_fx.config(state='normal')
                self.txt_lista_fx.delete(0, 'end')
                self.txt_lista_fx.insert(0, ",".join([f"{y:.4f}" for y in y_vals]))
                if modo == "puntos": self.txt_lista_fx.config(state='normal')
                else: self.txt_lista_fx.config(state='disabled')
                
            else:
                str_fx = self.txt_lista_fx.get()
                y_vals = [float(y.strip()) for y in str_fx.split(',') if y.strip()]
                
                if len(y_vals) != n:
                    raise ValueError(f"La cantidad de valores f(x) ({len(y_vals)}) no coincide con x ({n}).")
            
            # Mostrar Evaluaciones
            texto_eval = "ix_if(x_i)\n"
            for i in range(n):
                texto_eval += f"{i:02d}. {x_vals[i]:.8f} {y_vals[i]:.8f}\n"
            self.txt_evaluaciones.delete('1.0', 'end')
            self.txt_evaluaciones.insert('1.0', texto_eval)
            
            # Lógica de Integración Mixta
            # Prioridad: Simpson 3/8 (3 intervalos, 4 puntos) -> Simpson 1/3 (2 intervalos, 3 puntos) -> Trapecio (1 intervalo, 2 puntos)
            
            integral_total = 0
            texto_sub = "Segmentos:\n"
            
            i = 0
            segmentos = [] # Para graficar: (tipo, x_start, x_end, y_start, y_end, area)
            
            while i < n - 1:
                puntos_restantes = n - i
                
                # Intentar Simpson 3/8 (necesita 4 puntos: i, i+1, i+2, i+3)
                if puntos_restantes >= 4:
                    # Verificar equidistancia local
                    h1 = x_vals[i+1] - x_vals[i]
                    h2 = x_vals[i+2] - x_vals[i+1]
                    h3 = x_vals[i+3] - x_vals[i+2]
                    
                    if abs(h1-h2) < 1e-9 and abs(h2-h3) < 1e-9:
                        h = h1
                        area = (3*h/8) * (y_vals[i] + 3*y_vals[i+1] + 3*y_vals[i+2] + y_vals[i+3])
                        
                        texto_sub += f"[{x_vals[i]:.6f}, {x_vals[i+3]:.6f}] Simpson 3/8\n"
                        texto_sub += f"I≈{area:.10f}\n"
                        
                        integral_total += area
                        segmentos.append(('simpson38', i, i+3, area))
                        i += 3
                        continue
                
                # Intentar Simpson 1/3 (necesita 3 puntos: i, i+1, i+2)
                if puntos_restantes >= 3:
                    h1 = x_vals[i+1] - x_vals[i]
                    h2 = x_vals[i+2] - x_vals[i+1]
                    
                    if abs(h1-h2) < 1e-9:
                        h = h1
                        area = (h/3) * (y_vals[i] + 4*y_vals[i+1] + y_vals[i+2])
                        
                        texto_sub += f"[{x_vals[i]:.6f}, {x_vals[i+2]:.6f}] Simpson 1/3\n"
                        texto_sub += f"I≈{area:.10f}\n"
                        
                        integral_total += area
                        segmentos.append(('simpson13', i, i+2, area))
                        i += 2
                        continue
                
                # Fallback: Trapecio (2 puntos: i, i+1)
                h = x_vals[i+1] - x_vals[i]
                area = (h/2) * (y_vals[i] + y_vals[i+1])
                
                texto_sub += f"[{x_vals[i]:.6f}, {x_vals[i+1]:.6f}] Trapecio\n"
                texto_sub += f"I≈{area:.10f}\n"
                
                integral_total += area
                segmentos.append(('trapecio', i, i+1, area))
                i += 1
            
            self.txt_subintegrales.delete('1.0', 'end')
            self.txt_subintegrales.insert('1.0', texto_sub)
            
            self.lbl_total.config(text=f"Integral Total ≈ {integral_total:.10f}")
            self.lbl_subtitulo_grafica.config(text=f"Integración (I≈{integral_total:.6f})")
            
            self.graficar(x_vals, y_vals, segmentos)
            
        except Exception as e:
            messagebox.showerror("Error", str(e), parent=self)
            
    def graficar_manual(self):
        self.calcular()
        
    def graficar(self, x_vals, y_vals, segmentos):
        """Grafica los segmentos con diferentes colores."""
        try:
            self.ax.clear()
            
            # Graficar puntos
            self.ax.plot(x_vals, y_vals, 'bo', markersize=5, label='Datos')
            
            # Graficar línea de conexión suave (spline o lineal)
            # Para visualización simple, usamos lineal entre puntos
            self.ax.plot(x_vals, y_vals, 'b-', linewidth=0.5, alpha=0.5, label='Conexión')
            
            colores = {
                'simpson38': ('purple', 'Simpson 3/8'),
                'simpson13': ('orange', 'Simpson 1/3'),
                'trapecio': ('green', 'Trapecio')
            }
            
            labels_added = set()
            
            for tipo, idx_start, idx_end, area in segmentos:
                color, label = colores[tipo]
                
                # Extraer sub-segmento
                x_seg = x_vals[idx_start:idx_end+1]
                y_seg = y_vals[idx_start:idx_end+1]
                
                # Generar curva suave para el relleno
                if tipo == 'simpson38':
                    # Interpolación cúbica o simplemente rellenar bajo la curva interpolada
                    poly = np.polyfit(x_seg, y_seg, 3)
                    p = np.poly1d(poly)
                    x_fill = np.linspace(x_seg[0], x_seg[-1], 50)
                    y_fill = p(x_fill)
                elif tipo == 'simpson13':
                    poly = np.polyfit(x_seg, y_seg, 2)
                    p = np.poly1d(poly)
                    x_fill = np.linspace(x_seg[0], x_seg[-1], 50)
                    y_fill = p(x_fill)
                else: # Trapecio
                    x_fill = x_seg
                    y_fill = y_seg
                
                # Rellenar
                lbl = label if label not in labels_added else None
                self.ax.fill_between(x_fill, 0, y_fill, color=color, alpha=0.3, label=lbl)
                self.ax.plot(x_fill, y_fill, color=color, linewidth=1.5)
                
                # Líneas verticales
                self.ax.axvline(x_seg[0], color=color, linestyle='-', linewidth=0.5)
                self.ax.axvline(x_seg[-1], color=color, linestyle='-', linewidth=0.5)
                
                if lbl: labels_added.add(label)
            
            self.ax.axhline(0, color='k', linewidth=0.8)
            
            self.ax.set_xlabel('x', fontweight='bold')
            self.ax.set_ylabel('f(x)', fontweight='bold')
            self.ax.legend(loc='upper right', fancybox=True, shadow=True)
            self.ax.grid(True, alpha=0.3, linestyle='--', linewidth=0.5)
            
            self.canvas.draw()
            
        except Exception as e:
            print(e)
