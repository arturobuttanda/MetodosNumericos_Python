"""
Formulario unificado para Derivación Numérica (3 y 5 puntos).
Interfaz funcional que calcula derivadas correctamente.
"""

import tkinter as tk
from tkinter import ttk, messagebox
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from backend.derivacion import derivada_3_puntos_centrada, derivada_5_puntos_centrada
from backend.utils import parse_function


class FormularioDerivacion(tk.Toplevel):
    """Formulario para derivación numérica 3 y 5 puntos."""
    
    def __init__(self, parent, tipo="3puntos"):
        super().__init__(parent)
        
        self.tipo = tipo
        titulos = {
            "3puntos": "Derivación con 3 Puntos (Centrada)",
            "5puntos": "Derivación con 5 Puntos (Centrada)"
        }
        
        self.title(titulos.get(tipo, "Derivación"))
        self.geometry("700x550")
        self.configure(bg='#f0f0f0')
        
        self.transient(parent)
        self.grab_set()
        
        self.crear_widgets()
        
    def crear_widgets(self):
        """Crea widgets."""
        # Título
        titulos_display = {
            "3puntos": "Derivación con 3 Puntos (Centrada)",
            "5puntos": "Derivación con 5 Puntos (Centrada)"
        }
        
        titulo = tk.Label(
            self,
            text=titulos_display.get(self.tipo, "Derivación"),
            font=('Segoe UI', 18, 'bold'),
            bg='#f0f0f0'
        )
        titulo.pack(pady=(20, 20))
        
        # Frame principal
        frame_main = tk.Frame(self, bg='#f0f0f0', padx=20)
        frame_main.pack(fill='both', expand=True)
        
        # Datos de entrada
        frame_entrada = tk.LabelFrame(
            frame_main,
            text="Datos de Entrada",
            font=('Segoe UI', 10, 'bold'),
            bg='#f0f0f0',
            padx=15,
            pady=15
        )
        frame_entrada.pack(fill='x', pady=(0, 10))
        
        # Función
        tk.Label(
            frame_entrada,
            text="Función f(x):",
            font=('Segoe UI', 10),
            bg='#f0f0f0',
            width=18,
            anchor='w'
        ).grid(row=0, column=0, sticky='w', pady=5)
        
        self.txt_funcion = tk.Entry(frame_entrada, font=('Consolas', 10), width=40)
        self.txt_funcion.grid(row=0, column=1, sticky='ew', pady=5, padx=5)
        self.txt_funcion.insert(0, "x**2")
        
        # Punto x0
        tk.Label(
            frame_entrada,
            text="Punto x₀:",
            font=('Segoe UI', 10),
            bg='#f0f0f0',
            width=18,
            anchor='w'
        ).grid(row=1, column=0, sticky='w', pady=5)
        
        self.txt_x0 = tk.Entry(frame_entrada, font=('Segoe UI', 10), width=20)
        self.txt_x0.grid(row=1, column=1, sticky='w', pady=5, padx=5)
        self.txt_x0.insert(0, "2")
        
        # Paso h
        tk.Label(
            frame_entrada,
            text="Paso h:",
            font=('Segoe UI', 10),
            bg='#f0f0f0',
            width=18,
            anchor='w'
        ).grid(row=2, column=0, sticky='w', pady=5)
        
        self.txt_h = tk.Entry(frame_entrada, font=('Segoe UI', 10), width=20)
        self.txt_h.grid(row=2, column=1, sticky='w', pady=5, padx=5)
        self.txt_h.insert(0, "0.1")
        
        frame_entrada.grid_columnconfigure(1, weight=1)
        
        # Info de fórmula
        frame_info = tk.LabelFrame(
            frame_main,
            text="Información de la Fórmula",
            font=('Segoe UI', 10, 'bold'),
            bg='#f0f0f0',
            padx=15,
            pady=10
        )
        frame_info.pack(fill='x', pady=(0, 10))
        
        if self.tipo == "3puntos":
            formula_texto = "f'(x₀) ≈ [f(x₀+h) - f(x₀-h)] / (2h)"
            puntos_texto = "Usa 3 puntos: x₀-h, x₀, x₀+h"
        else:  # 5puntos
            formula_texto = "f'(x₀) ≈ [-f(x₀+2h) + 8f(x₀+h) - 8f(x₀-h) + f(x₀-2h)] / (12h)"
            puntos_texto = "Usa 5 puntos: x₀-2h, x₀-h, x₀, x₀+h, x₀+2h"
        
        tk.Label(
            frame_info,
            text=f"Fórmula: {formula_texto}",
            font=('Consolas', 9),
            bg='#f0f0f0',
            wraplength=600,
            justify='left'
        ).pack(anchor='w', pady=2)
        
        tk.Label(
            frame_info,
            text=puntos_texto,
            font=('Segoe UI', 9, 'italic'),
            bg='#f0f0f0',
            fg='#666'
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
        frame_resultados.pack(fill='both', expand=True, pady=(0, 10))
        
        # Tabla de resultados
        self.tree = ttk.Treeview(
            frame_resultados,
            columns=('descripcion', 'valor'),
            show='headings',
            height=8
        )
        
        self.tree.heading('descripcion', text='Descripción')
        self.tree.heading('valor', text='Valor')
        
        self.tree.column('descripcion', width=300)
        self.tree.column('valor', width=250)
        
        scrollbar = ttk.Scrollbar(frame_resultados, orient='vertical', command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Botones
        frame_botones = tk.Frame(frame_main, bg='#f0f0f0')
        frame_botones.pack(pady=15)
        
        tk.Button(
            frame_botones,
            text="Calcular",
            font=('Segoe UI', 10),
            bg='#90EE90',
            width=12,
            command=self.calcular
        ).pack(side='left', padx=5)
        
        tk.Button(
            frame_botones,
            text="Cerrar",
            font=('Segoe UI', 10),
            bg='#FFB6C1',
            width=12,
            command=self.destroy
        ).pack(side='left', padx=5)
    
    def calcular(self):
        """Calcula la derivada."""
        # Limpiar tabla
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        try:
            # Parsear función
            funcion_str = self.txt_funcion.get()
            f = parse_function(funcion_str)
            
            # Leer valores
            x0 = float(self.txt_x0.get())
            h = float(self.txt_h.get())
            
            if abs(h) < 1e-10:
                messagebox.showerror("Error", "El paso h debe ser diferente de cero", parent=self)
                return
            
            # Calcular derivada según el tipo
            if self.tipo == "3puntos":
                derivada, _, _ = derivada_3_puntos_centrada(f, x0, h)
                tipo_str = "Diferencia Centrada de 3 Puntos"
                
                # Calcular puntos usados
                punto_menor = x0 - h
                punto_mayor = x0 + h
                f_menor = f(punto_menor)
                f_mayor = f(punto_mayor)
                
                self.tree.insert('', 'end', values=('Tipo de fórmula', tipo_str))
                self.tree.insert('', 'end', values=('Función', funcion_str))
                self.tree.insert('', 'end', values=('Punto de evaluación x₀', f"{x0}"))
                self.tree.insert('', 'end', values=('Paso h', f"{h}"))
                self.tree.insert('', 'end', values=('', ''))
                self.tree.insert('', 'end', values=('Puntos utilizados:', ''))
                self.tree.insert('', 'end', values=(f'  x₀-h = {punto_menor}', f'f({punto_menor}) = {f_menor:.8f}'))
                self.tree.insert('', 'end', values=(f'  x₀+h = {punto_mayor}', f'f({punto_mayor}) = {f_mayor:.8f}'))
                self.tree.insert('', 'end', values=('', ''))
                self.tree.insert('', 'end', values=('Derivada aproximada f\'(x₀)', f"{derivada:.10f}"))
                
            else:  # 5puntos
                derivada, _, _ = derivada_5_puntos_centrada(f, x0, h)
                tipo_str = "Diferencia Centrada de 5 Puntos"
                
                # Calcular puntos usados
                puntos = {
                    'x₀-2h': x0 - 2*h,
                    'x₀-h': x0 - h,
                    'x₀': x0,
                    'x₀+h': x0 + h,
                    'x₀+2h': x0 + 2*h
                }
                
                self.tree.insert('', 'end', values=('Tipo de fórmula', tipo_str))
                self.tree.insert('', 'end', values=('Función', funcion_str))
                self.tree.insert('', 'end', values=('Punto de evaluación x₀', f"{x0}"))
                self.tree.insert('', 'end', values=('Paso h', f"{h}"))
                self.tree.insert('', 'end', values=('', ''))
                self.tree.insert('', 'end', values=('Puntos utilizados:', ''))
                for nombre, valor in puntos.items():
                    f_val = f(valor)
                    self.tree.insert('', 'end', values=(f'  {nombre} = {valor}', f'f({valor}) = {f_val:.8f}'))
                self.tree.insert('', 'end', values=('', ''))
                self.tree.insert('', 'end', values=('Derivada aproximada f\'(x₀)', f"{derivada:.10f}"))
            
            messagebox.showinfo(
                "Resultado",
                f"{tipo_str}\n\nf'({x0}) ≈ {derivada:.10f}",
                parent=self
            )
            
        except ValueError as e:
            messagebox.showerror("Error", "Ingrese valores numéricos válidos", parent=self)
        except Exception as e:
            messagebox.showerror("Error", f"Error al calcular:\n{str(e)}", parent=self)
