"""
Formulario para Derivada Interpolante.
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

from backend.interpolacion import derivada_interpolante, neville


class FormularioDerivadaInterpolante(tk.Toplevel):
    """Formulario para Derivada Interpolante."""
    
    def __init__(self, parent):
        super().__init__(parent)
        
        self.title("Derivada Interpolante")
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
        frame_izq = ttk.LabelFrame(main_container, text="Datos de Entrada", padding=15)
        frame_izq.pack(side='left', fill='y', padx=(0, 10))
        
        ttk.Label(frame_izq, text="Derivada Interpolante", font=('Segoe UI', 13, 'bold')).pack(pady=(0, 20))
        
        ttk.Label(
            frame_izq,
            text="Calcula la derivada usando\ndiferenciación del polinomio\ninterpolante de Lagrange",
            font=('Segoe UI', 9, 'italic'),
            foreground='#555',
            justify='center'
        ).pack(pady=10)
        
        # Tabla de puntos
        ttk.Label(frame_izq, text="Puntos conocidos (x, y):", font=('Segoe UI', 10)).pack(anchor='w', pady=(10, 5))
        
        frame_tabla_entrada = ttk.Frame(frame_izq)
        frame_tabla_entrada.pack(fill='both', expand=True, pady=5)
        
        scrollbar_entrada = ttk.Scrollbar(frame_tabla_entrada)
        scrollbar_entrada.pack(side='right', fill='y')
        
        self.tabla_puntos = ttk.Treeview(
            frame_tabla_entrada,
            columns=('x', 'y'),
            show='headings',
            height=8,
            yscrollcommand=scrollbar_entrada.set
        )
        scrollbar_entrada.config(command=self.tabla_puntos.yview)
        
        self.tabla_puntos.heading('x', text='x')
        self.tabla_puntos.heading('y', text='y')
        self.tabla_puntos.column('x', width=100, anchor='center')
        self.tabla_puntos.column('y', width=100, anchor='center')
        
        self.tabla_puntos.pack(fill='both', expand=True)
        
        # Datos de ejemplo (y = x²)
        ejemplos = [(1, 1), (2, 4), (3, 9), (4, 16)]
        for x, y in ejemplos:
            self.tabla_puntos.insert('', 'end', values=(x, y))
        
        # Controles
        frame_controles = ttk.Frame(frame_izq)
        frame_controles.pack(pady=10)
        
        ttk.Label(frame_controles, text="x:").grid(row=0, column=0, padx=5)
        self.txt_x = ttk.Entry(frame_controles, width=10)
        self.txt_x.grid(row=0, column=1, padx=5)
        
        ttk.Label(frame_controles, text="y:").grid(row=0, column=2, padx=5)
        self.txt_y = ttk.Entry(frame_controles, width=10)
        self.txt_y.grid(row=0, column=3, padx=5)
        
        ttk.Button(frame_controles, text="➕ Agregar", command=self.agregar_punto, width=12).grid(row=1, column=0, columnspan=2, pady=5)
        ttk.Button(frame_controles, text="➖ Eliminar", command=self.eliminar_punto, width=12).grid(row=1, column=2, columnspan=2, pady=5)
        
        # Punto donde derivar
        ttk.Label(frame_izq, text="Punto donde derivar (x):", font=('Segoe UI', 10)).pack(anchor='w', pady=(15, 5))
        self.txt_derivar = ttk.Entry(frame_izq, width=25, font=('Consolas', 10))
        self.txt_derivar.pack(pady=5)
        self.txt_derivar.insert(0, "2.5")
        
        # Botones
        frame_botones = ttk.Frame(frame_izq)
        frame_botones.pack(pady=30)
        
        ttk.Button(frame_botones, text="▶ Calcular", command=self.calcular, width=18).grid(row=0, column=0, pady=5)
        ttk.Button(frame_botones, text="✕ Cerrar", command=self.destroy, width=18).grid(row=1, column=0, pady=5)
        
        # RESULTADOS
        frame_der = ttk.Frame(main_container)
        frame_der.pack(side='right', fill='both', expand=True)
        
        # Resultado
        frame_resultado = ttk.LabelFrame(frame_der, text="Resultado", padding=10)
        frame_resultado.pack(fill='x', pady=(0, 10))
        
        self.txt_resultado = tk.Text(
            frame_resultado,
            height=8,
            width=70,
            font=('Consolas', 10),
            wrap='word'
        )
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
    
    def agregar_punto(self):
        """Agrega un punto a la tabla."""
        try:
            x = float(self.txt_x.get())
            y = float(self.txt_y.get())
            self.tabla_puntos.insert('', 'end', values=(x, y))
            self.txt_x.delete(0, 'end')
            self.txt_y.delete(0, 'end')
        except ValueError:
            messagebox.showerror("Error", "Ingrese valores numéricos válidos")
    
    def eliminar_punto(self):
        """Elimina el punto seleccionado."""
        seleccion = self.tabla_puntos.selection()
        if seleccion:
            self.tabla_puntos.delete(seleccion)
    
    def calcular(self):
        """Calcula la derivada interpolante."""
        try:
            # Obtener puntos
            items = self.tabla_puntos.get_children()
            if len(items) < 2:
                messagebox.showerror("Error", "Se necesitan al menos 2 puntos")
                return
            
            x_data = []
            y_data = []
            
            for item in items:
                valores = self.tabla_puntos.item(item)['values']
                x_data.append(float(valores[0]))
                y_data.append(float(valores[1]))
            
            x_data = np.array(x_data)
            y_data = np.array(y_data)
            
            x_derivar = float(self.txt_derivar.get())
            
            # Calcular derivada
            valor_derivada, formula_derivada = derivada_interpolante(x_data, y_data, x_derivar)
            
            # Mostrar resultado
            texto_resultado = f"Derivada Interpolante\n"
            texto_resultado += "="*50 + "\n\n"
            texto_resultado += f"P'({x_derivar}) ≈ {valor_derivada:.10f}\n\n"
            texto_resultado += f"Fórmula de la derivada:\n"
            texto_resultado += f"P'(x) = {formula_derivada}\n"
            
            self.txt_resultado.config(state='normal')
            self.txt_resultado.delete('1.0', 'end')
            self.txt_resultado.insert('1.0', texto_resultado)
            self.txt_resultado.config(state='disabled')
            
            # Graficar
            self.graficar(x_data, y_data, x_derivar, valor_derivada)
            
            messagebox.showinfo(
                "Resultado",
                f"P'({x_derivar}) ≈ {valor_derivada:.8f}",
                parent=self
            )
            
        except Exception as e:
            messagebox.showerror("Error", str(e), parent=self)
    
    def graficar(self, x_data, y_data, x_deriv, y_prima):
        """Grafica el polinomio y su derivada."""
        try:
            self.ax.clear()
            
            x_min = min(x_data.min(), x_deriv) - 1
            x_max = max(x_data.max(), x_deriv) + 1
            x_plot = np.linspace(x_min, x_max, 200)
            
            # Polinomio interpolante
            y_plot = []
            for x in x_plot:
                try:
                    y, _ = neville(x_data, y_data, x)
                    y_plot.append(y)
                except:
                    y_plot.append(np.nan)
            
            # Derivada (usando diferencias finitas numéricas)
            dy_plot = np.gradient(y_plot, x_plot)
            
            # Graficar
            self.ax.plot(x_plot, y_plot, 'b-', linewidth=2, label='P(x) - Polinomio')
            self.ax.plot(x_plot, dy_plot, 'r--', linewidth=2, label="P'(x) - Derivada")
            self.ax.plot(x_data, y_data, 'bo', markersize=8, label='Puntos conocidos')
            self.ax.plot(x_deriv, y_prima, 'rd', markersize=12, label=f"P'({x_deriv:.2f}) = {y_prima:.4f}")
            
            self.ax.set_xlabel('x')
            self.ax.set_ylabel('y')
            self.ax.set_title('Derivada Interpolante', fontweight='bold')
            self.ax.legend()
            self.ax.grid(True, alpha=0.3)
            self.ax.axhline(0, color='k', linestyle='-', linewidth=0.5)
            
            self.canvas.draw()
        except:
            pass
