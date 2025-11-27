"""
Formulario para Diferencias Divididas de Newton.
Interfaz simplificada con entrada por comas.
"""

import tkinter as tk
from tkinter import ttk, messagebox
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

import numpy as np
from backend.interpolacion import diferencias_divididas


class FormularioDiferenciasDivididas(tk.Toplevel):
    """Formulario para diferencias divididas."""
    
    def __init__(self, parent):
        super().__init__(parent)
        
        self.title("Polinomio de Newton - Diferencias Divididas")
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
            text="Polinomio de Newton - Diferencias Divididas",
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
        self.txt_x.insert(0, "Ej: 0, 1, 2, 3")
        self.txt_x.config(fg='gray')
        self.txt_x.bind('<FocusIn>', lambda e: self.limpiar_placeholder(self.txt_x, "Ej: 0, 1, 2, 3"))
        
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
        self.txt_y.insert(0, "Ej: 1, 2.7183, 7.3891, 20.0855")
        self.txt_y.config(fg='gray')
        self.txt_y.bind('<FocusIn>', lambda e: self.limpiar_placeholder(self.txt_y, "Ej: 1, 2.7183, 7.3891, 20.0855"))
        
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
        self.txt_eval.insert(0, "Opcional: Punto donde evaluar P(x)")
        self.txt_eval.config(fg='gray')
        self.txt_eval.bind('<FocusIn>', lambda e: self.limpiar_placeholder(self.txt_eval, "Opcional: Punto donde evaluar P(x)"))
        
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

        btn_exportar = tk.Button(
            frame_botones,
            text="Exportar Excel",
            font=('Segoe UI', 10),
            bg='#87CEFA',
            width=12,
            command=self.exportar
        )
        btn_exportar.pack(side='left', padx=5)
        
        # Tabla de Diferencias Divididas
        frame_tabla = tk.LabelFrame(
            self,
            text="Tabla de Diferencias Divididas f[:]:",
            font=('Segoe UI', 10, 'bold'),
            bg='#f0f0f0',
            padx=10,
            pady=10
        )
        frame_tabla.pack(fill='both', expand=True, padx=20, pady=(0, 10))
        
        scroll_tabla = tk.Scrollbar(frame_tabla)
        scroll_tabla.pack(side='right', fill='y')
        
        scroll_h = tk.Scrollbar(frame_tabla, orient='horizontal')
        scroll_h.pack(side='bottom', fill='x')
        
        self.txt_tabla = tk.Text(
            frame_tabla,
            height=8,
            font=('Consolas', 9),
            bg='#D3D3D3',
            wrap='none',
            yscrollcommand=scroll_tabla.set,
            xscrollcommand=scroll_h.set
        )
        self.txt_tabla.pack(fill='both', expand=True)
        scroll_tabla.config(command=self.txt_tabla.yview)
        scroll_h.config(command=self.txt_tabla.xview)
        
        # Polinomio Interpolante de Newton
        frame_polinomio = tk.LabelFrame(
            self,
            text="Polinomio Interpolante de Newton:",
            font=('Segoe UI', 10, 'bold'),
            bg='#f0f0f0',
            padx=10,
            pady=10
        )
        frame_polinomio.pack(fill='both', expand=True, padx=20, pady=(0, 20))
        
        scroll_pol = tk.Scrollbar(frame_polinomio)
        scroll_pol.pack(side='right', fill='y')
        
        self.txt_polinomio = tk.Text(
            frame_polinomio,
            height=6,
            font=('Consolas', 9),
            bg='#90EE90',
            wrap='word',
            yscrollcommand=scroll_pol.set
        )
        self.txt_polinomio.pack(fill='both', expand=True)
        scroll_pol.config(command=self.txt_polinomio.yview)
        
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
        self.txt_tabla.delete('1.0', 'end')
        self.txt_polinomio.delete('1.0', 'end')
        
        # Restaurar placeholders
        self.txt_x.insert(0, "Ej: 0, 1, 2, 3")
        self.txt_x.config(fg='gray')
        self.txt_y.insert(0, "Ej: 1, 2.7183, 7.3891, 20.0855")
        self.txt_y.config(fg='gray')
        self.txt_eval.insert(0, "Opcional: Punto donde evaluar P(x)")
        self.txt_eval.config(fg='gray')
    
    def calcular(self):
        """Calcula diferencias divididas."""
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
            
            # Validar
            if len(x_values) != len(y_values):
                messagebox.showerror("Error", "Debe haber la misma cantidad de puntos x y valores f(x)", parent=self)
                return
            
            if len(x_values) < 2:
                messagebox.showerror("Error", "Se necesitan al menos 2 puntos", parent=self)
                return
            
            # Convertir a arrays
            x_data = np.array(x_values)
            y_data = np.array(y_values)
            
            # Determinar punto a evaluar
            eval_str = self.txt_eval.get()
            if eval_str and not eval_str.startswith("Opcional"):
                x_interp = float(eval_str)
            else:
                # Usar punto medio como default para mostrar el polinomio
                x_interp = (x_data[0] + x_data[-1]) / 2
            
            # Calcular diferencias divididas
            valor, tabla, polinomio_str = diferencias_divididas(x_data, y_data, x_interp)
            
            # Mostrar tabla de diferencias divididas
            self.txt_tabla.delete('1.0', 'end')
            
            n = len(x_data)
            
            # Encabezado
            header = "i\tx[i]\t\tf[x[i]]\t\t"
            for j in range(1, n):
                header += f"f[x[i]...x[i+{j}]]\t"
            self.txt_tabla.insert('1.0', header + "\n")
            self.txt_tabla.insert('end', "-" * (20 * n) + "\n")
            
            # Datos
            for i in range(n):
                linea = f"{i}\t{x_data[i]:.4f}\t\t{tabla[i, 0]:.6f}\t\t"
                for j in range(1, n - i):
                    linea += f"{tabla[i, j]:.6f}\t"
                self.txt_tabla.insert('end', linea + "\n")
            
            # Mostrar polinomio
            self.txt_polinomio.delete('1.0', 'end')
            self.txt_polinomio.insert('1.0', f"P(x) = {polinomio_str}\n\n")
            self.txt_polinomio.insert('end', f"Grado del polinomio: {n - 1}\n")
            self.txt_polinomio.insert('end', f"Número de puntos: {n}")
            
            # Si hay evaluación
            if eval_str and not eval_str.startswith("Opcional"):
                self.txt_polinomio.insert('end', f"\n\nEn x = {x_interp}:")
                self.txt_polinomio.insert('end', f"\nP({x_interp}) = {valor:.8f}")
                
                messagebox.showinfo(
                    "Resultado",
                    f"Interpolación completada\n\nP({x_interp}) = {valor:.8f}",
                    parent=self
                )
            else:
                messagebox.showinfo("Resultado", "Polinomio calculado exitosamente", parent=self)
            data.append([])
            data.append(["Polinomio Interpolante:"])
            data.append([polinomio_str])
            
            if exportar_excel(data, headers, sheet_name="Diferencias Divididas"):
                messagebox.showinfo("Éxito", "Datos exportados correctamente")
                
        except Exception as e:
            messagebox.showerror("Error", f"Error al exportar: {str(e)}")

