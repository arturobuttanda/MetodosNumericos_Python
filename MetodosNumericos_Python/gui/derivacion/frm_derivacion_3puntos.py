"""
Formulario para Derivación Numérica con 3 Puntos.
Calcula f(x) automáticamente desde la función ingresada.
"""

import tkinter as tk
from tkinter import ttk, messagebox
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from backend.utils import parse_function
import sympy as sp


class FormularioDerivacion3Puntos(tk.Toplevel):
    """Formulario para derivación con 3 puntos."""
    
    def __init__(self, parent):
        super().__init__(parent)
        
        self.title("Derivación Numérica con 3 Puntos")
        self.geometry("800x550")
        self.configure(bg='#f0f0f0')
        
        self.transient(parent)
        self.grab_set()
        
        self.crear_widgets()
        
    def crear_widgets(self):
        """Crea widgets."""
        # Título
        titulo = tk.Label(
            self,
            text="Derivación con 3 Puntos",
            font=('Segoe UI', 18, 'bold'),
            bg='#f0f0f0'
        )
        titulo.pack(pady=(20, 20))
        
        # Frame principal horizontal
        frame_main = tk.Frame(self, bg='#f0f0f0', padx=20)
        frame_main.pack(fill='both', expand=True)
        
        # Frame izquierdo (puntos)
        frame_izq = tk.Frame(frame_main, bg='#f0f0f0')
        frame_izq.pack(side='left', fill='both', expand=True, padx=(0, 10))
        
        # Función
        tk.Label(frame_izq, text="Función:", font=('Segoe UI', 10), bg='#f0f0f0').pack(anchor='w', pady=5)
        self.txt_funcion = tk.Entry(frame_izq, font=('Consolas', 10), width=40)
        self.txt_funcion.pack(fill='x', pady=5)
        self.txt_funcion.insert(0, "5*x*cos(3*x+8)")
        
        tk.Label(frame_izq, text="Puntos (igualmente espaciados)", font=('Segoe UI', 9, 'italic'), bg='#f0f0f0', fg='#666').pack(anchor='w', pady=2)
        
        # Frame para los 3 puntos
        frame_puntos = tk.Frame(frame_izq, bg='#f0f0f0')
        frame_puntos.pack(fill='x', pady=10)
        
        self.txt_x = []
        self.txt_fx = []
        valores_x = ['2', '2.2', '2.4']
        
        for i in range(3):
            # x
            tk.Label(frame_puntos, text=f"x{i}:", font=('Segoe UI', 10), bg='#f0f0f0', width=5).grid(row=0, column=i*2, padx=5)
            entry_x = tk.Entry(frame_puntos, font=('Segoe UI', 10), width=12)
            entry_x.grid(row=0, column=i*2+1, padx=5)
            entry_x.insert(0, valores_x[i])
            self.txt_x.append(entry_x)
            
            # f(x) - calculado automáticamente
            tk.Label(frame_puntos, text=f"f(x{i}):", font=('Segoe UI', 10), bg='#f0f0f0', width=5).grid(row=1, column=i*2, padx=5, pady=10)
            entry_fx = tk.Entry(frame_puntos, font=('Segoe UI', 10), width=12, state='readonly', bg='#E8E8E8')
            entry_fx.grid(row=1, column=i*2+1, padx=5, pady=10)
            self.txt_fx.append(entry_fx)
        
        # Frame derecho (tipo de fórmula)
        frame_der = tk.LabelFrame(
            frame_main,
            text="Tipo de Fórmula",
            font=('Segoe UI', 10, 'bold'),
            bg='#f0f0f0',
            padx=15,
            pady=10
        )
        frame_der.pack(side='right', fill='y')
        
        self.tipo_formula = tk.StringVar(value="adelante")
        
        tk.Radiobutton(
            frame_der,
            text="Hacia adelante (→)",
            variable=self.tipo_formula,
            value="adelante",
            font=('Segoe UI', 10),
            bg='#f0f0f0'
        ).pack(anchor='w', pady=5)
        
        tk.Radiobutton(
            frame_der,
            text="Centrada (→)",
            variable=self.tipo_formula,
            value="centrada",
            font=('Segoe UI', 10),
            bg='#f0f0f0'
        ).pack(anchor='w', pady=5)
        
        tk.Radiobutton(
            frame_der,
            text="Hacia atrás (←)",
            variable=self.tipo_formula,
            value="atras",
            font=('Segoe UI', 10),
            bg='#f0f0f0'
        ).pack(anchor='w', pady=5)
        
        # Resultados
        frame_resultados = tk.LabelFrame(
            self,
            text="Resultados:",
            font=('Segoe UI', 10, 'bold'),
            bg='#f0f0f0',
            padx=20,
            pady=10
        )
        frame_resultados.pack(fill='both', expand=True, padx=20, pady=(0, 10))
        
        self.tree = ttk.Treeview(
            frame_resultados,
            columns=('descripcion', 'valor'),
            show='headings',
            height=8
        )
        
        self.tree.heading('descripcion', text='f´(x)')
        self.tree.heading('valor', text='Derivada aprox')
        self.tree.column('descripcion', width=250)
        self.tree.column('valor', width=200)
        
        scrollbar = ttk.Scrollbar(frame_resultados, orient='vertical', command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Botones
        frame_botones = tk.Frame(self, bg='#f0f0f0')
        frame_botones.pack(pady=15)
        
        tk.Button(frame_botones, text="Calcular", font=('Segoe UI', 10), width=12, command=self.calcular).pack(side='left', padx=5)
        tk.Button(frame_botones, text="Cerrar", font=('Segoe UI', 10), width=12, command=self.destroy).pack(side='left', padx=5)
    
    def calcular(self):
        """Calcula la derivada."""
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        try:
            # Parsear función
            funcion_str = self.txt_funcion.get()
            f = parse_function(funcion_str)
            
            # Leer puntos x
            x_vals = [float(self.txt_x[i].get()) for i in range(3)]
            
            # Calcular f(x) automáticamente
            f_vals = [f(x) for x in x_vals]
            
            # Actualizar campos f(x)
            for i in range(3):
                self.txt_fx[i].config(state='normal')
                self.txt_fx[i].delete(0, 'end')
                self.txt_fx[i].insert(0, f"{f_vals[i]:.10f}")
                self.txt_fx[i].config(state='readonly')
            
            # Calcular h
            h = x_vals[1] - x_vals[0]
            tipo = self.tipo_formula.get()
            
            if tipo == "centrada":
                derivada = (f_vals[2] - f_vals[0]) / (2 * h)
                punto_eval = x_vals[1]
                formula = "f´(x₀) = 1/(2h)"
                tipo_str = "Centrada"
                
            elif tipo == "adelante":
                derivada = (-3*f_vals[0] + 4*f_vals[1] - f_vals[2]) / (2 * h)
                punto_eval = x_vals[0]
                formula = "f´(x₀) = 1/(2h)"
                tipo_str = "Extremo Prog"
                
            else:  # atras
                derivada = (3*f_vals[2] - 4*f_vals[1] + f_vals[0]) / (2 * h)
                punto_eval = x_vals[2]
                formula = "f´(x₂) = 1/(2h)"
                tipo_str = "Extremo Regr"
            
            # Calcular derivada exacta usando sympy
            try:
                x_sym = sp.Symbol('x')
                expr = sp.sympify(funcion_str.replace('^', '**'))
                deriv_exacta_expr = sp.diff(expr, x_sym)
                deriv_exacta = float(deriv_exacta_expr.subs(x_sym, punto_eval))
                error = abs(deriv_exacta - derivada)
                tiene_exacta = True
            except:
                tiene_exacta = False
            
            # Mostrar resultados
            self.tree.insert('', 'end', values=('Tipo de Formula', tipo_str))
            self.tree.insert('', 'end', values=('Puntos utilizados', f'x₀={x_vals[0]}, x₁={x_vals[1]}, x₂={x_vals[2]}'))
            self.tree.insert('', 'end', values=('Fórmula', formula))
            self.tree.insert('', 'end', values=('', ''))
            self.tree.insert('', 'end', values=('f´(x₀)', f"{derivada:.8f}"))
            self.tree.insert('', 'end', values=('Distancia h', f"{h:.6f}"))
            
            if tiene_exacta:
                self.tree.insert('', 'end', values=('Derivada Exacta', f"{deriv_exacta:.8f}"))
                self.tree.insert('', 'end', values=('Error', f"{error:.4E}"))
                
                messagebox.showinfo(
                    "Resultado",
                    f"Derivada aproximada = {derivada:.8f}\nError = {error:.4E}",
                    parent=self
                )
            else:
                messagebox.showinfo("Resultado", f"Derivada aproximada = {derivada:.8f}", parent=self)
            
        except ValueError:
            messagebox.showerror("Error", "Ingrese valores numéricos válidos", parent=self)
        except Exception as e:
            messagebox.showerror("Error", f"Error al evaluar la función:\n{str(e)}", parent=self)
