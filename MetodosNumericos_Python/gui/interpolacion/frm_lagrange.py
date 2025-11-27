"""
Formulario para Interpolación de Lagrange.
Interfaz simplificada con entrada por comas.
"""

import tkinter as tk
from tkinter import ttk, messagebox
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

import numpy as np
from backend.interpolacion import interpolacion_lagrange


class FormularioLagrange(tk.Toplevel):
    """Formulario para interpolación de Lagrange."""
    
    def __init__(self, parent):
        super().__init__(parent)
        
        self.title("Interpolación de Lagrange")
        self.geometry("850x700")
        self.configure(bg='#f0f0f0')
        
        self.transient(parent)
        self.grab_set()
        
        self.crear_widgets()
        
    def crear_widgets(self):
        """Crea widgets."""
        # Título
        titulo = tk.Label(
            self,
            text="Interpolación de Lagrange",
            font=('Segoe UI', 18, 'bold'),
            bg='#f0f0f0'
        )
        titulo.pack(pady=(20, 20))
        
        # Frame de datos de entrada
        frame_entrada = tk.LabelFrame(
            self,
            text="Datos de Entrada",
            font=('Segoe UI', 10, 'bold'),
            bg='#f0f0f0',
            padx=15,
            pady=15
        )
        frame_entrada.pack(fill='x', padx=20, pady=(0, 10))
        
        # Número de puntos
        frame_n = tk.Frame(frame_entrada, bg='#f0f0f0')
        frame_n.pack(fill='x', pady=5)
        
        tk.Label(
            frame_n,
            text="Número de puntos (n):",
            font=('Segoe UI', 10),
            bg='#f0f0f0',
            width=25,
            anchor='w'
        ).pack(side='left')
        
        self.txt_n = tk.Entry(frame_n, font=('Segoe UI', 10), width=10)
        self.txt_n.pack(side='left', padx=10)
        
        # Puntos x
        frame_x = tk.Frame(frame_entrada, bg='#f0f0f0')
        frame_x.pack(fill='x', pady=5)
        
        tk.Label(
            frame_x,
            text="Puntos x separados por comas:",
            font=('Segoe UI', 10),
            bg='#f0f0f0',
            width=25,
            anchor='w'
        ).pack(side='left')
        
        self.txt_x = tk.Entry(frame_x, font=('Segoe UI', 10))
        self.txt_x.pack(side='left', fill='x', expand=True, padx=10)
        self.txt_x.insert(0, "Ej: 0, 1, 2, 3, 4")
        self.txt_x.config(fg='gray')
        self.txt_x.bind('<FocusIn>', lambda e: self.limpiar_placeholder(self.txt_x, "Ej: 0, 1, 2, 3, 4"))
        
        # Valores f(x)
        frame_y = tk.Frame(frame_entrada, bg='#f0f0f0')
        frame_y.pack(fill='x', pady=5)
        
        tk.Label(
            frame_y,
            text="Valores f(x) separados por comas:",
            font=('Segoe UI', 10),
            bg='#f0f0f0',
            width=25,
            anchor='w'
        ).pack(side='left')
        
        self.txt_y = tk.Entry(frame_y, font=('Segoe UI', 10))
        self.txt_y.pack(side='left', fill='x', expand=True, padx=10)
        self.txt_y.insert(0, "Ej: 1, 2.7183, 7.3891, 20.0855, 54.5982")
        self.txt_y.config(fg='gray')
        self.txt_y.bind('<FocusIn>', lambda e: self.limpiar_placeholder(self.txt_y, "Ej: 1, 2.7183, 7.3891, 20.0855, 54.5982"))
        
        # Punto a evaluar
        frame_eval = tk.Frame(frame_entrada, bg='#f0f0f0')
        frame_eval.pack(fill='x', pady=5)
        
        tk.Label(
            frame_eval,
            text="Punto a evaluar (opcional):",
            font=('Segoe UI', 10),
            bg='#f0f0f0',
            width=25,
            anchor='w'
        ).pack(side='left')
        
        self.txt_eval = tk.Entry(frame_eval, font=('Segoe UI', 10))
        self.txt_eval.pack(side='left', fill='x', expand=True, padx=10)
        self.txt_eval.insert(0, "Opcional: Punto donde evaluar P(x) y P'(x)")
        self.txt_eval.config(fg='gray')
        self.txt_eval.bind('<FocusIn>', lambda e: self.limpiar_placeholder(self.txt_eval, "Opcional: Punto donde evaluar P(x) y P'(x)"))
        
        # Botones
        frame_botones = tk.Frame(self, bg='#f0f0f0')
        frame_botones.pack(pady=15)
        
        btn_calcular = tk.Button(
            frame_botones,
            text="Calcular",
            font=('Segoe UI', 10),
            bg='#90EE90',
            width=12,
            command=self.calcular
        )
        btn_calcular.pack(side='left', padx=5)
        
        btn_limpiar = tk.Button(
            frame_botones,
            text="Limpiar",
            font=('Segoe UI', 10),
            bg='#FFD700',
            width=12,
            command=self.limpiar
        )
        btn_limpiar.pack(side='left', padx=5)
        
        btn_cerrar = tk.Button(
            frame_botones,
            text="Cerrar",
            font=('Segoe UI', 10),
            bg='#FFB6C1',
            width=12,
            command=self.destroy
        )
        btn_cerrar.pack(side='left', padx=5)
        
        # Polinomio Interpolante
        frame_polinomio = tk.LabelFrame(
            self,
            text="Polinomio Interpolante de Lagrange:",
            font=('Segoe UI', 10, 'bold'),
            bg='#f0f0f0',
            padx=10,
            pady=10
        )
        frame_polinomio.pack(fill='both', expand=True, padx=20, pady=(0, 10))
        
        scroll_pol = tk.Scrollbar(frame_polinomio)
        scroll_pol.pack(side='right', fill='y')
        
        self.txt_polinomio = tk.Text(
            frame_polinomio,
            height=6,
            font=('Consolas', 9),
            wrap='word',
            yscrollcommand=scroll_pol.set
        )
        self.txt_polinomio.pack(fill='both', expand=True)
        scroll_pol.config(command=self.txt_polinomio.yview)
        
        # Derivada del Polinomio
        frame_derivada = tk.LabelFrame(
            self,
            text="Derivada del Polinomio Interpolante P'(x):",
            font=('Segoe UI', 10, 'bold'),
            bg='#f0f0f0',
            padx=10,
            pady=10
        )
        frame_derivada.pack(fill='both', expand=True, padx=20, pady=(0, 20))
        
        scroll_der = tk.Scrollbar(frame_derivada)
        scroll_der.pack(side='right', fill='y')
        
        self.txt_derivada = tk.Text(
            frame_derivada,
            height=6,
            font=('Consolas', 9),
            bg='#90EE90',
            wrap='word',
            yscrollcommand=scroll_der.set
        )
        self.txt_derivada.pack(fill='both', expand=True)
        scroll_der.config(command=self.txt_derivada.yview)
        
    def limpiar_placeholder(self, widget, placeholder):
        """Limpia el placeholder cuando se hace focus."""
        if widget.get() == placeholder:
            widget.delete(0, 'end')
            widget.config(fg='black')
    
    def limpiar(self):
        """Limpia todos los campos."""
        self.txt_n.delete(0, 'end')
        self.txt_x.delete(0, 'end')
        self.txt_y.delete(0, 'end')
        self.txt_eval.delete(0, 'end')
        self.txt_polinomio.delete('1.0', 'end')
        self.txt_derivada.delete('1.0', 'end')
        
        # Restaurar placeholders
        self.txt_x.insert(0, "Ej: 0, 1, 2, 3, 4")
        self.txt_x.config(fg='gray')
        self.txt_y.insert(0, "Ej: 1, 2.7183, 7.3891, 20.0855, 54.5982")
        self.txt_y.config(fg='gray')
        self.txt_eval.insert(0, "Opcional: Punto donde evaluar P(x) y P'(x)")
        self.txt_eval.config(fg='gray')
    
    def calcular(self):
        """Calcula interpolación de Lagrange."""
        try:
            # Leer puntos x
            x_str = self.txt_x.get()
            if x_str.startswith("Ej:"):
                messagebox.showerror("Error", "Ingrese los puntos x", parent=self)
                return
            
            x_values = [float(val.strip()) for val in x_str.split(',')]
            
            # Leer valores y
            y_str = self.txt_y.get()
            if y_str.startswith("Ej:"):
                messagebox.showerror("Error", "Ingrese los valores f(x)", parent=self)
                return
            
            y_values = [float(val.strip()) for val in y_str.split(',')]
            
            # Validar longitudes
            if len(x_values) != len(y_values):
                messagebox.showerror("Error", "Debe haber la misma cantidad de puntos x y valores f(x)", parent=self)
                return
            
            if len(x_values) < 2:
                messagebox.showerror("Error", "Se necesitan al menos 2 puntos", parent=self)
                return
            
            # Convertir a arrays
            x_data = np.array(x_values)
            y_data = np.array(y_values)
            
            # Calcular polinomio
            from scipy.interpolate import lagrange
            poly = lagrange(x_data, y_data)
            
            # Mostrar polinomio
            polinomio_str = np.poly1d(poly).__str__()
            self.txt_polinomio.delete('1.0', 'end')
            self.txt_polinomio.insert('1.0', f"P(x) = {polinomio_str}\n\n")
            self.txt_polinomio.insert('end', f"Grado del polinomio: {len(x_data) - 1}\n")
            self.txt_polinomio.insert('end', f"Número de puntos: {len(x_data)}")
            
            # Calcular derivada
            deriv = np.polyder(poly)
            derivada_str = np.poly1d(deriv).__str__()
            
            self.txt_derivada.delete('1.0', 'end')
            self.txt_derivada.insert('1.0', f"P'(x) = {derivada_str}\n\n")
            
            # Si hay punto a evaluar
            eval_str = self.txt_eval.get()
            if eval_str and not eval_str.startswith("Opcional"):
                try:
                    x_eval = float(eval_str)
                    
                    # Evaluar polinomio
                    y_eval = poly(x_eval)
                    deriv_eval = deriv(x_eval)
                    
                    self.txt_polinomio.insert('end', f"\n\nEn x = {x_eval}:")
                    self.txt_polinomio.insert('end', f"\nP({x_eval}) = {y_eval:.8f}")
                    
                    self.txt_derivada.insert('end', f"En x = {x_eval}:")
                    self.txt_derivada.insert('end', f"\nP'({x_eval}) = {deriv_eval:.8f}")
                    
                    messagebox.showinfo(
                        "Resultado",
                        f"Interpolación completada\n\nP({x_eval}) = {y_eval:.8f}\nP'({x_eval}) = {deriv_eval:.8f}",
                        parent=self
                    )
                except ValueError:
                    pass
            else:
                messagebox.showinfo("Resultado", "Polinomio calculado exitosamente", parent=self)
                
        except Exception as e:
            messagebox.showerror("Error", f"Error al calcular:\n{str(e)}", parent=self)
