"""
Formulario para Extrapolación de Richardson para Derivación.
Interfaz mejorada con tabla de Richardson y análisis de error.
"""

import tkinter as tk
from tkinter import ttk, messagebox
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from backend.derivacion import richardson_derivada
from backend.utils import parse_function
import numpy as np
import sympy as sp


class FormularioRichardson(tk.Toplevel):
    """Formulario para Richardson."""
    
    def __init__(self, parent):
        super().__init__(parent)
        
        self.title("Extrapolación de Richardson - Derivación")
        self.geometry("900x600")
        self.configure(bg='#f0f0f0')
        
        self.transient(parent)
        self.grab_set()
        
        self.crear_widgets()
        
    def crear_widgets(self):
        """Crea widgets."""
        # Título
        titulo = tk.Label(
            self,
            text="Extrapolación de Richardson",
            font=('Segoe UI', 18, 'bold'),
            bg='#f0f0f0'
        )
        titulo.pack(pady=(20, 20))
        
        # Frame principal
        frame_main = tk.Frame(self, bg='#f0f0f0', padx=30)
        frame_main.pack(fill='both', expand=True)
        
        # Entradas
        tk.Label(frame_main, text="Función:", font=('Segoe UI', 10), bg='#f0f0f0').grid(row=0, column=0, sticky='w', pady=8)
        self.txt_funcion = tk.Entry(frame_main, font=('Consolas', 10), width=30)
        self.txt_funcion.grid(row=0, column=1, sticky='w', pady=8, padx=10)
        self.txt_funcion.insert(0, "ln(x)")
        
        tk.Label(frame_main, text="Punto a evaluar (x₀):", font=('Segoe UI', 10), bg='#f0f0f0').grid(row=1, column=0, sticky='w', pady=8)
        self.txt_x0 = tk.Entry(frame_main, font=('Segoe UI', 10), width=15)
        self.txt_x0.grid(row=1, column=1, sticky='w', pady=8, padx=10)
        self.txt_x0.insert(0, "1.8")
        
        tk.Label(frame_main, text="Tamaño de h:", font=('Segoe UI', 10), bg='#f0f0f0').grid(row=2, column=0, sticky='w', pady=8)
        self.txt_h = tk.Entry(frame_main, font=('Segoe UI', 10), width=15)
        self.txt_h.grid(row=2, column=1, sticky='w', pady=8, padx=10)
        self.txt_h.insert(0, "0.1")
        
        tk.Label(frame_main, text="Nivel de precisión (k):", font=('Segoe UI', 10), bg='#f0f0f0').grid(row=3, column=0, sticky='w', pady=8)
        self.txt_k = tk.Entry(frame_main, font=('Segoe UI', 10), width=15)
        self.txt_k.grid(row=3, column=1, sticky='w', pady=8, padx=10)
        self.txt_k.insert(0, "3")
        
        # Botones
        frame_botones = tk.Frame(frame_main, bg='#f0f0f0')
        frame_botones.grid(row=4, column=0, columnspan=2, pady=20)
        
        tk.Button(frame_botones, text="Calcular", font=('Segoe UI', 10), width=12, command=self.calcular).pack(side='left', padx=5)
        tk.Button(frame_botones, text="Cerrar", font=('Segoe UI', 10), width=12, command=self.destroy).pack(side='left', padx=5)
        
        # Frame horizontal para tabla y resultado
        frame_inferior = tk.Frame(self, bg='#f0f0f0', padx=30)
        frame_inferior.pack(fill='both', expand=True, pady=(0, 20))
        
        # Tabla de Richardson (izquierda)
        frame_tabla = tk.LabelFrame(
            frame_inferior,
            text="Tabla de Richardson:",
            font=('Segoe UI', 10, 'bold'),
            bg='#f0f0f0',
            padx=10,
            pady=10
        )
        frame_tabla.pack(side='left', fill='both', expand=True, padx=(0, 10))
        
        self.tree = ttk.Treeview(
            frame_tabla,
            columns=('h', 'N1', 'N2', 'N3'),
            show='headings',
            height=8
        )
        
        self.tree.heading('h', text='h')
        self.tree.heading('N1', text='N1(h)')
        self.tree.heading('N2', text='N2(h)')
        self.tree.heading('N3', text='N3(h)')
        
        self.tree.column('h', width=100, anchor='center')
        self.tree.column('N1', width=120, anchor='center')
        self.tree.column('N2', width=120, anchor='center')
        self.tree.column('N3', width=120, anchor='center')
        
        scrollbar = ttk.Scrollbar(frame_tabla, orient='vertical', command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Panel derecho (resultado y error)
        frame_derecho = tk.Frame(frame_inferior, bg='#f0f0f0', width=250)
        frame_derecho.pack(side='right', fill='y')
        frame_derecho.pack_propagate(False)
        
        # Resultado Final
        frame_resultado = tk.LabelFrame(
            frame_derecho,
            text="Resultado Final",
            font=('Segoe UI', 10, 'bold'),
            bg='#f0f0f0',
            padx=15,
            pady=15
        )
        frame_resultado.pack(fill='x', pady=(0, 10))
        
        self.lbl_resultado = tk.Label(
            frame_resultado,
            text="",
            font=('Segoe UI', 14, 'bold'),
            bg='#f0f0f0',
            fg='#2c3e50'
        )
        self.lbl_resultado.pack()
        
        # Análisis de Error
        frame_error = tk.LabelFrame(
            frame_derecho,
            text="Análisis de Error",
            font=('Segoe UI', 10, 'bold'),
            bg='#f0f0f0',
            padx=15,
            pady=15
        )
        frame_error.pack(fill='both', expand=True)
        
        self.lbl_derivada_exacta = tk.Label(
            frame_error,
            text="Derivada exacta:\nf'(x₀) = ",
            font=('Segoe UI', 9),
            bg='#f0f0f0',
            justify='left'
        )
        self.lbl_derivada_exacta.pack(anchor='w', pady=5)
        
        self.lbl_error = tk.Label(
            frame_error,
            text="Cota del error:\n",
            font=('Segoe UI', 9),
            bg='#f0f0f0',
            justify='left'
        )
        self.lbl_error.pack(anchor='w', pady=5)
        
    def calcular(self):
        """Calcula Richardson."""
        # Limpiar tabla
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        try:
            funcion_str = self.txt_funcion.get()
            f = parse_function(funcion_str)
            
            x0 = float(self.txt_x0.get())
            h = float(self.txt_h.get())
            k = int(self.txt_k.get())
            
            if k < 1 or k > 10:
                messagebox.showerror("Error", "k debe estar entre 1 y 10", parent=self)
                return
            
            # Calcular Richardson
            tabla, mejor_aprox = richardson_derivada(f, x0, h, k)
            
            # Mostrar tabla
            for i in range(k):
                h_actual = h / (2**i)
                valores = [f"{h_actual:.6f}"]
                
                for j in range(min(i + 1, k)):
                    if j <= i:
                        valores.append(f"{tabla[i, j]:.10f}")
                    else:
                        valores.append("")
                
                # Rellenar columnas vacías
                while len(valores) < 4:
                    valores.append("")
                
                self.tree.insert('', 'end', values=valores)
            
            # Mostrar resultado final
            self.lbl_resultado.config(text=f"{mejor_aprox:.10f}")
            
            # Calcular derivada exacta y error
            try:
                x_sym = sp.Symbol('x')
                # Reemplazar ln por log
                funcion_sympy = funcion_str.replace('ln', 'log').replace('^', '**')
                expr = sp.sympify(funcion_sympy)
                deriv_exacta_expr = sp.diff(expr, x_sym)
                deriv_exacta = float(deriv_exacta_expr.subs(x_sym, x0))
                error = abs(deriv_exacta - mejor_aprox)
                
                self.lbl_derivada_exacta.config(text=f"Derivada exacta:\nf'({x0}) = {deriv_exacta:.10f}")
                self.lbl_error.config(text=f"Cota del error:\n{error:.10E}")
                
                messagebox.showinfo(
                    "Resultado",
                    f"Extrapolación completada\n\nResultado: {mejor_aprox:.10f}\nError: {error:.10E}",
                    parent=self
                )
            except Exception as e:
                self.lbl_derivada_exacta.config(text="Derivada exacta:\nNo se pudo calcular")
                self.lbl_error.config(text="Cota del error:\nN/A")
                
                messagebox.showinfo(
                    "Resultado",
                    f"Extrapolación completada\n\nResultado: {mejor_aprox:.10f}",
                    parent=self
                )
            
        except ValueError:
            messagebox.showerror("Error", "Ingrese valores numéricos válidos", parent=self)
        except Exception as e:
            messagebox.showerror("Error", f"Error al calcular:\n{str(e)}", parent=self)
