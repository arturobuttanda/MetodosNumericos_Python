"""
Formulario para Derivación Numérica con 5 Puntos.
Calcula f(x) automáticamente desde la función ingresada.
"""

import tkinter as tk
from tkinter import ttk, messagebox
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from backend.utils import parse_function
import sympy as sp


class FormularioDerivacion5Puntos(tk.Toplevel):
    """Formulario para derivación con 5 puntos."""
    
    def __init__(self, parent):
        super().__init__(parent)
        
        self.title("Derivación Numérica con 5 Puntos")
        self.geometry("900x550")
        self.configure(bg='#f0f0f0')
        
        self.transient(parent)
        self.grab_set()
        
        self.crear_widgets()
        
    def crear_widgets(self):
        """Crea widgets."""
        titulo = tk.Label(self, text="Derivación con 5 Puntos", font=('Segoe UI', 18, 'bold'), bg='#f0f0f0')
        titulo.pack(pady=(20, 20))
        
        frame_main = tk.Frame(self, bg='#f0f0f0', padx=20)
        frame_main.pack(fill='both', expand=True)
        
        frame_izq = tk.Frame(frame_main, bg='#f0f0f0')
        frame_izq.pack(side='left', fill='both', expand=True, padx=(0, 10))
        
        tk.Label(frame_izq, text="Función:", font=('Segoe UI', 10), bg='#f0f0f0').pack(anchor='w', pady=5)
        self.txt_funcion = tk.Entry(frame_izq, font=('Consolas', 10), width=40)
        self.txt_funcion.pack(fill='x', pady=5)
        self.txt_funcion.insert(0, "x**2")
        
        tk.Label(frame_izq, text="Puntos (igualmente espaciados)", font=('Segoe UI', 9, 'italic'), bg='#f0f0f0', fg='#666').pack(anchor='w', pady=2)
        
        frame_puntos = tk.Frame(frame_izq, bg='#f0f0f0')
        frame_puntos.pack(fill='x', pady=10)
        
        self.txt_x = []
        self.txt_fx = []
        valores_x = ['0', '1', '2', '3', '4']
        
        for i in range(5):
            tk.Label(frame_puntos, text=f"x{i}:", font=('Segoe UI', 9), bg='#f0f0f0', width=4).grid(row=0, column=i*2, padx=2)
            entry_x = tk.Entry(frame_puntos, font=('Segoe UI', 9), width=8)
            entry_x.grid(row=0, column=i*2+1, padx=2)
            entry_x.insert(0, valores_x[i])
            self.txt_x.append(entry_x)
            
            tk.Label(frame_puntos, text=f"f(x{i}):", font=('Segoe UI', 9), bg='#f0f0f0', width=4).grid(row=1, column=i*2, padx=2, pady=5)
            entry_fx = tk.Entry(frame_puntos, font=('Segoe UI', 9), width=8, state='readonly', bg='#E8E8E8')
            entry_fx.grid(row=1, column=i*2+1, padx=2, pady=5)
            self.txt_fx.append(entry_fx)
        
        frame_der = tk.LabelFrame(frame_main, text="Tipo de Fórmula", font=('Segoe UI', 10, 'bold'), bg='#f0f0f0', padx=15, pady=10)
        frame_der.pack(side='right', fill='y')
        
        self.tipo_formula = tk.StringVar(value="centrada")
        
        tk.Radiobutton(frame_der, text="Hacia adelante (→)", variable=self.tipo_formula, value="adelante", font=('Segoe UI', 10), bg='#f0f0f0').pack(anchor='w', pady=5)
        tk.Radiobutton(frame_der, text="Centrada (Punto Medio)", variable=self.tipo_formula, value="centrada", font=('Segoe UI', 10), bg='#f0f0f0').pack(anchor='w', pady=5)
        tk.Radiobutton(frame_der, text="Hacia atrás (←)", variable=self.tipo_formula, value="atras", font=('Segoe UI', 10), bg='#f0f0f0').pack(anchor='w', pady=5)
        
        frame_resultados = tk.LabelFrame(self, text="Resultados:", font=('Segoe UI', 10, 'bold'), bg='#f0f0f0', padx=20, pady=10)
        frame_resultados.pack(fill='both', expand=True, padx=20, pady=(0, 10))
        
        self.tree = ttk.Treeview(frame_resultados, columns=('descripcion', 'valor'), show='headings', height=8)
        self.tree.heading('descripcion', text='f´(x)')
        self.tree.heading('valor', text='Derivada aprox')
        self.tree.column('descripcion', width=350)
        self.tree.column('valor', width=250)
        
        scrollbar = ttk.Scrollbar(frame_resultados, orient='vertical', command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        self.tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        frame_botones = tk.Frame(self, bg='#f0f0f0')
        frame_botones.pack(pady=15)
        
        tk.Button(frame_botones, text="Calcular", font=('Segoe UI', 10), width=12, command=self.calcular).pack(side='left', padx=5)
        tk.Button(frame_botones, text="Cerrar", font=('Segoe UI', 10), width=12, command=self.destroy).pack(side='left', padx=5)
    
    def calcular(self):
        """Calcula la derivada."""
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        try:
            funcion_str = self.txt_funcion.get()
            f = parse_function(funcion_str)
            
            x_vals = [float(self.txt_x[i].get()) for i in range(5)]
            f_vals = [f(x) for x in x_vals]
            
            for i in range(5):
                self.txt_fx[i].config(state='normal')
                self.txt_fx[i].delete(0, 'end')
                self.txt_fx[i].insert(0, f"{f_vals[i]:.10f}")
                self.txt_fx[i].config(state='readonly')
            
            h = x_vals[1] - x_vals[0]
            tipo = self.tipo_formula.get()
            
            if tipo == "centrada":
                derivada = (-f_vals[0] + 8*f_vals[1] - 8*f_vals[3] + f_vals[4]) / (12 * h)
                punto_eval = x_vals[2]
                tipo_str = "Centrada"
                
            elif tipo == "adelante":
                derivada = (-25*f_vals[0] + 48*f_vals[1] - 36*f_vals[2] + 16*f_vals[3] - 3*f_vals[4]) / (12 * h)
                punto_eval = x_vals[0]
                tipo_str = "Extremo Prog"
                
            else:
                derivada = (25*f_vals[4] - 48*f_vals[3] + 36*f_vals[2] - 16*f_vals[1] + 3*f_vals[0]) / (12 * h)
                punto_eval = x_vals[4]
                tipo_str = "Extremo Regr"
            
            try:
                x_sym = sp.Symbol('x')
                expr = sp.sympify(funcion_str.replace('^', '**'))
                deriv_exacta_expr = sp.diff(expr, x_sym)
                deriv_exacta = float(deriv_exacta_expr.subs(x_sym, punto_eval))
                error = abs(deriv_exacta - derivada)
                tiene_exacta = True
            except:
                tiene_exacta = False
            
            self.tree.insert('', 'end', values=('Tipo de Fórmula', tipo_str))
            self.tree.insert('', 'end', values=('Puntos', f'x₀={x_vals[0]}, ..., x₄={x_vals[4]}'))
            self.tree.insert('', 'end', values=('Fórmula', 'Diferencias finitas 5 puntos'))
            self.tree.insert('', 'end', values=('', ''))
            self.tree.insert('', 'end', values=('f´(x)', f"{derivada:.8f}"))
            self.tree.insert('', 'end', values=('Distancia h', f"{h:.6f}"))
            
            if tiene_exacta:
                self.tree.insert('', 'end', values=('Derivada Exacta', f"{deriv_exacta:.8f}"))
                self.tree.insert('', 'end', values=('Error', f"{error:.4E}"))
                messagebox.showinfo("Resultado", f"Derivada aproximada = {derivada:.8f}\nError = {error:.4E}", parent=self)
            else:
                messagebox.showinfo("Resultado", f"Derivada aproximada = {derivada:.8f}", parent=self)
            
        except ValueError:
            messagebox.showerror("Error", "Valores numéricos inválidos", parent=self)
        except Exception as e:
            messagebox.showerror("Error", f"Error:\n{str(e)}", parent=self)
