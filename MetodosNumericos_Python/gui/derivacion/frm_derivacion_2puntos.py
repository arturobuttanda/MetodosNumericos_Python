"""
Formulario para Derivación Numérica con 2 Puntos.
"""

import tkinter as tk
from tkinter import ttk, messagebox
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from backend.derivacion import derivada_2_puntos_progresiva, derivada_2_puntos_regresiva
from backend.utils import parse_function


class FormularioDerivacion2Puntos(tk.Toplevel):
    """Formulario para derivación con 2 puntos."""
    
    def __init__(self, parent):
        super().__init__(parent)
        
        self.title("Derivación Numérica con 2 Puntos")
        self.geometry("650x450")
        self.configure(bg='#f0f0f0')
        
        self.transient(parent)
        self.grab_set()
        
        self.crear_widgets()
        
    def crear_widgets(self):
        """Crea widgets."""
        # Título
        titulo = tk.Label(
            self,
            text="Derivación con 2 Puntos",
            font=('Segoe UI', 18, 'bold'),
            bg='#f0f0f0'
        )
        titulo.pack(pady=(20, 20))
        
        # Frame principal
        frame_main = tk.Frame(self, bg='#f0f0f0', padx=20)
        frame_main.pack(fill='both', expand=True)
        
        # Función
        tk.Label(
            frame_main,
            text="Función:",
            font=('Segoe UI', 10),
            bg='#f0f0f0'
        ).grid(row=0, column=0, sticky='w', pady=5)
        
        self.txt_funcion = tk.Entry(frame_main, font=('Segoe UI', 10), width=40)
        self.txt_funcion.grid(row=0, column=1, columnspan=3, sticky='ew', pady=5, padx=5)
        self.txt_funcion.insert(0, "Puntos (igualmente espaciados)")
        self.txt_funcion.config(fg='gray')
        self.txt_funcion.bind('<FocusIn>', lambda e: self.limpiar_placeholder())
        
        # Puntos
        frame_puntos = tk.LabelFrame(
            frame_main,
            bg='#f0f0f0',
            padx=10,
            pady=10
        )
        frame_puntos.grid(row=1, column=0, columnspan=4, sticky='ew', pady=10)
        
        # x0
        tk.Label(frame_puntos, text="x0:", font=('Segoe UI', 10), bg='#f0f0f0').grid(row=0, column=0, sticky='e', padx=5)
        self.txt_x0 = tk.Entry(frame_puntos, font=('Segoe UI', 10), width=15)
        self.txt_x0.grid(row=0, column=1, padx=5)
        self.txt_x0.insert(0, "0")
        
        # x1
        tk.Label(frame_puntos, text="x1:", font=('Segoe UI', 10), bg='#f0f0f0').grid(row=0, column=2, sticky='e', padx=5)
        self.txt_x1 = tk.Entry(frame_puntos, font=('Segoe UI', 10), width=15)
        self.txt_x1.grid(row=0, column=3, padx=5)
        self.txt_x1.insert(0, "1")
        
        # f(x0)
        tk.Label(frame_puntos, text="f(x0):", font=('Segoe UI', 10), bg='#f0f0f0').grid(row=1, column=0, sticky='e', padx=5, pady=5)
        self.txt_fx0 = tk.Entry(frame_puntos, font=('Segoe UI', 10), width=15)
        self.txt_fx0.grid(row=1, column=1, padx=5, pady=5)
        
        # f(x1)
        tk.Label(frame_puntos, text="f(x1):", font=('Segoe UI', 10), bg='#f0f0f0').grid(row=1, column=2, sticky='e', padx=5, pady=5)
        self.txt_fx1 = tk.Entry(frame_puntos, font=('Segoe UI', 10), width=15)
        self.txt_fx1.grid(row=1, column=3, padx=5, pady=5)
        
        # Tipo de Fórmula
        frame_tipo = tk.LabelFrame(
            frame_main,
            text="Tipo de Fórmula",
            font=('Segoe UI', 10),
            bg='#f0f0f0',
            padx=15,
            pady=10
        )
        frame_tipo.grid(row=2, column=0, columnspan=4, sticky='ew', pady=10)
        
        self.tipo_formula = tk.StringVar(value="adelante")
        
        tk.Radiobutton(
            frame_tipo,
            text="Hacia adelante (→)",
            variable=self.tipo_formula,
            value="adelante",
            font=('Segoe UI', 10),
            bg='#f0f0f0'
        ).pack(anchor='w', pady=2)
        
        tk.Radiobutton(
            frame_tipo,
            text="Hacia atrás (←)",
            variable=self.tipo_formula,
            value="atras",
            font=('Segoe UI', 10),
            bg='#f0f0f0'
        ).pack(anchor='w', pady=2)
        
        # Resultados
        frame_resultados = tk.LabelFrame(
            frame_main,
            text="Resultados:",
            font=('Segoe UI', 10, 'bold'),
            bg='#f0f0f0',
            padx=10,
            pady=10
        )
        frame_resultados.grid(row=3, column=0, columnspan=4, sticky='nsew', pady=10)
        frame_main.grid_rowconfigure(3, weight=1)
        
        # Tabla de resultados
        self.tree = ttk.Treeview(
            frame_resultados,
            columns=('descripcion', 'valor'),
            show='headings',
            height=6
        )
        
        self.tree.heading('descripcion', text='Descripción')
        self.tree.heading('valor', text='Valor')
        
        self.tree.column('descripcion', width=300)
        self.tree.column('valor', width=200)
        
        scrollbar = ttk.Scrollbar(frame_resultados, orient='vertical', command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Botones
        frame_botones = tk.Frame(frame_main, bg='#f0f0f0')
        frame_botones.grid(row=4, column=0, columnspan=4, pady=15)
        
        tk.Button(
            frame_botones,
            text="Calcular",
            font=('Segoe UI', 10),
            width=12,
            command=self.calcular
        ).pack(side='left', padx=5)
        
        tk.Button(
            frame_botones,
            text="Cerrar",
            font=('Segoe UI', 10),
            width=12,
            command=self.destroy
        ).pack(side='left', padx=5)
        
        frame_main.grid_columnconfigure(1, weight=1)
        frame_main.grid_columnconfigure(3, weight=1)
        
    def limpiar_placeholder(self):
        """Limpia el placeholder."""
        if self.txt_funcion.get() == "Puntos (igualmente espaciados)":
            self.txt_funcion.delete(0, 'end')
            self.txt_funcion.config(fg='black')
    
    def calcular(self):
        """Calcula la derivada."""
        # Limpiar tabla
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        try:
            # Leer valores
            x0 = float(self.txt_x0.get())
            x1 = float(self.txt_x1.get())
            fx0 = float(self.txt_fx0.get())
            fx1 = float(self.txt_fx1.get())
            
            h = x1 - x0
            
            if abs(h) < 1e-10:
                messagebox.showerror("Error", "Los puntos x0 y x1 deben ser diferentes", parent=self)
                return
            
            tipo = self.tipo_formula.get()
            
            if tipo == "adelante":
                # Derivada progresiva: f'(x0) ≈ (f(x1) - f(x0)) / h
                derivada = (fx1 - fx0) / h
                punto = x0
                formula = "f'(x₀) ≈ [f(x₁) - f(x₀)] / h"
                tipo_str = "Diferencia Progresiva (Hacia adelante)"
            else:
                # Derivada regresiva: f'(x1) ≈ (f(x1) - f(x0)) / h
                derivada = (fx1 - fx0) / h
                punto = x1
                formula = "f'(x₁) ≈ [f(x₁) - f(x₀)] / h"
                tipo_str = "Diferencia Regresiva (Hacia atrás)"
            
            # Mostrar resultados
            self.tree.insert('', 'end', values=('Tipo de fórmula', tipo_str))
            self.tree.insert('', 'end', values=('Fórmula', formula))
            self.tree.insert('', 'end', values=('Paso h', f"{h:.6f}"))
            self.tree.insert('', 'end', values=('Punto de evaluación', f"x = {punto}"))
            self.tree.insert('', 'end', values=('f(x₀)', f"{fx0:.8f}"))
            self.tree.insert('', 'end', values=('f(x₁)', f"{fx1:.8f}"))
            self.tree.insert('', 'end', values=('', ''))
            self.tree.insert('', 'end', values=('Derivada aproximada', f"{derivada:.10f}"))
            
            messagebox.showinfo(
                "Resultado",
                f"Derivada calculada\n\nf'({punto}) ≈ {derivada:.10f}",
                parent=self
            )
            
        except ValueError as e:
            messagebox.showerror("Error", "Ingrese valores numéricos válidos", parent=self)
        except Exception as e:
            messagebox.showerror("Error", f"Error al calcular:\n{str(e)}", parent=self)
