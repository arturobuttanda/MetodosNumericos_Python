"""
Formulario para el método de Punto Fijo.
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

from backend.ecuaciones import punto_fijo
from backend.utils import parse_function, validar_entradas


class FormularioPuntoFijo(tk.Toplevel):
    """Formulario para el método de Punto Fijo."""
    
    def __init__(self, parent):
        super().__init__(parent)
        
        self.title("Método de Punto Fijo")
        self.geometry("1400x800")
        self.configure(bg='#f5f5f5')
        
        self.raiz_aproximada = 0
        self.x0_inicial = 0
        self.transient(parent)
        self.grab_set()
        
        self.crear_widgets()
        
    def crear_widgets(self):
        """Crea todos los widgets del formulario."""
        main_container = ttk.Frame(self)
        main_container.pack(fill='both', expand=True, padx=10, pady=10)
        
        # COLUMNA IZQUIERDA: INPUTS
        frame_izq = ttk.LabelFrame(main_container, text="Parámetros de Entrada", padding=15)
        frame_izq.pack(side='left', fill='y', padx=(0, 10))
        
        ttk.Label(frame_izq, text="Punto Fijo", font=('Segoe UI', 16, 'bold')).pack(pady=(0, 20))
        
        ttk.Label(frame_izq, text="Función g(x):", font=('Segoe UI', 10)).pack(anchor='w', pady=(10, 5))
        self.txt_funcion = ttk.Entry(frame_izq, width=45, font=('Consolas', 10))
        self.txt_funcion.pack(pady=5)
        self.txt_funcion.insert(0, "(x**3 + 2)/5")
        
        ttk.Label(frame_izq, text="Punto inicial (x₀):", font=('Segoe UI', 10)).pack(anchor='w', pady=(10, 5))
        self.txt_x0 = ttk.Entry(frame_izq, width=25, font=('Consolas', 10))
        self.txt_x0.pack(pady=5)
        self.txt_x0.insert(0, "1.0")
        
        ttk.Label(frame_izq, text="Error máximo:", font=('Segoe UI', 10)).pack(anchor='w', pady=(10, 5))
        self.txt_error = ttk.Entry(frame_izq, width=25, font=('Consolas', 10))
        self.txt_error.pack(pady=5)
        self.txt_error.insert(0, "0.000001")
        
        ttk.Label(frame_izq, text="Iteraciones máximas:", font=('Segoe UI', 10)).pack(anchor='w', pady=(10, 5))
        self.txt_iter = ttk.Entry(frame_izq, width=25, font=('Consolas', 10))
        self.txt_iter.pack(pady=5)
        self.txt_iter.insert(0, "100")
        
        # Nota informativa
        nota = ttk.Label(
            frame_izq, 
            text="Nota: La función debe estar en la forma\ng(x), donde x = g(x).\nNo f(x) = 0.",
            font=('Segoe UI', 9, 'italic'),
            foreground='#555'
        )
        nota.pack(pady=15)
        
        # Botones
        frame_botones = ttk.Frame(frame_izq)
        frame_botones.pack(pady=30)
        
        ttk.Button(frame_botones, text="▶ Calcular", command=self.calcular, width=15).grid(row=0, column=0, padx=5, pady=5)
        ttk.Button(frame_botones, text="📊 Graficar", command=self.graficar, width=15).grid(row=0, column=1, padx=5, pady=5)
        ttk.Button(frame_botones, text="Exportar Excel", command=self.exportar, width=15).grid(row=1, column=0, padx=5, pady=5)
        ttk.Button(frame_botones, text="✕ Cerrar", command=self.destroy, width=15).grid(row=1, column=1, padx=5, pady=5)
        
        # COLUMNA DERECHA: RESULTADOS
        frame_der = ttk.Frame(main_container)
        frame_der.pack(side='right', fill='both', expand=True)
        
        frame_tabla = ttk.LabelFrame(frame_der, text="Iteraciones", padding=10)
        frame_tabla.pack(fill='both', expand=False, pady=(0, 10))
        
        scrollbar = ttk.Scrollbar(frame_tabla)
        scrollbar.pack(side='right', fill='y')
        
        self.tabla = ttk.Treeview(
            frame_tabla,
            columns=('i', 'xn', 'xn1', 'error'),
            show='headings',
            height=10,
            yscrollcommand=scrollbar.set
        )
        scrollbar.config(command=self.tabla.yview)
        
        columnas = {
            'i': ('i', 60),
            'xn': ('xₙ', 150),
            'xn1': ('xₙ₊₁ = g(xₙ)', 150),
            'error': ('Error', 150)
        }
        
        for col_id, (texto, ancho) in columnas.items():
            self.tabla.heading(col_id, text=texto)
            self.tabla.column(col_id, width=ancho, anchor='center')
        
        self.tabla.pack(fill='both', expand=True)
        
        # Gráfica
        frame_grafica = ttk.LabelFrame(frame_der, text="Gráfica", padding=10)
        frame_grafica.pack(fill='both', expand=True)
        
        self.figura = Figure(figsize=(8, 5), dpi=100)
        self.ax = self.figura.add_subplot(111)
        self.ax.grid(True, alpha=0.3)
        
        self.canvas = FigureCanvasTkAgg(self.figura, master=frame_grafica)
        self.canvas.get_tk_widget().pack(fill='both', expand=True)
        
    def calcular(self):
        """Ejecuta el método de Punto Fijo."""
        for item in self.tabla.get_children():
            self.tabla.delete(item)
        
        funcion = self.txt_funcion.get()
        valido, mensaje = validar_entradas(
            self.txt_x0.get(),
            self.txt_error.get(),
            self.txt_iter.get()
        )
        
        if not valido:
            messagebox.showerror("Error", mensaje)
            return
        
        try:
            x0 = float(self.txt_x0.get())
            error_max = float(self.txt_error.get())
            max_iter = int(self.txt_iter.get())
            
            self.x0_inicial = x0
            
            exito, raiz, iteraciones = punto_fijo(funcion, x0, error_max, max_iter)
            
            for iter in iteraciones:
                self.tabla.insert('', 'end', values=(
                    iter.i,
                    f"{iter.xn:.8f}",
                    f"{iter.xn1:.8f}",
                    f"{iter.error:.8f}"
                ))
            
            self.raiz_aproximada = raiz
            self.graficar()
            
            if exito:
                messagebox.showinfo(
                    "Resultado",
                    f"✓ Solución encontrada\n\nPunto fijo: x = {raiz:.10f}\nIteraciones: {len(iteraciones)}",
                    parent=self
                )
            else:
                messagebox.showwarning(
                    "Advertencia",
                    f"No convergió en {max_iter} iteraciones.\n\nMejor aproximación: {raiz:.10f}",
                    parent=self
                )
        except Exception as e:
            messagebox.showerror("Error", str(e), parent=self)

    def exportar(self):
        """Exporta los resultados a Excel con información completa."""
        try:
            if not hasattr(self, 'tabla') or not self.tabla.get_children():
                messagebox.showwarning("Advertencia", "No hay datos para exportar")
                return
                
            from backend.export_utils import exportar_excel_completo, extraer_datos_treeview, obtener_headers_treeview
            
            data = extraer_datos_treeview(self.tabla)
            headers = obtener_headers_treeview(self.tabla)
            
            metadata = {
                'titulo_metodo': 'MÉTODO DE PUNTO FIJO',
                'parametros': {
                    'Función g(x)': self.txt_funcion.get(),
                    'Punto inicial (x₀)': self.txt_x0.get(),
                    'Error máximo': self.txt_error.get(),
                    'Iteraciones máximas': self.txt_iter.get()
                },
                'resultados': {
                    'Punto fijo aproximado': f"{self.raiz_aproximada:.10f}" if hasattr(self, 'raiz_aproximada') else "N/A",
                    'Iteraciones realizadas': len(data)
                }
            }
            
            if exportar_excel_completo(data, headers, metadata=metadata, figura=self.figura):
                messagebox.showinfo("Éxito", "Datos exportados correctamente")
                
        except Exception as e:
            messagebox.showerror("Error", f"Error al exportar: {str(e)}")

    
    def graficar(self):
        """Grafica g(x) y la recta y = x."""
        try:
            funcion_str = self.txt_funcion.get()
            x0 = float(self.txt_x0.get()) if self.x0_inicial == 0 else self.x0_inicial
            g = parse_function(funcion_str)
            
            if self.raiz_aproximada != 0:
                rango = abs(self.raiz_aproximada - x0) * 3
            else:
                rango = 5
            
            if rango < 5:
                rango = 5
            
            x_min = self.raiz_aproximada - rango if self.raiz_aproximada != 0 else x0 - rango
            x_max = self.raiz_aproximada + rango if self.raiz_aproximada != 0 else x0 + rango
            x = np.linspace(x_min, x_max, 500)
            
            y_g = np.array([g(xi) for xi in x])
            y_identidad = x
            
            self.ax.clear()
            self.ax.plot(x, y_g, 'b-', linewidth=2, label=f'g(x) = {funcion_str}')
            self.ax.plot(x, y_identidad, 'k--', linewidth=1.5, label='y = x')
            self.ax.plot(x0, g(x0), 'ro', markersize=10, label=f'x₀ = {x0}')
            
            if self.raiz_aproximada != 0:
                self.ax.plot(
                    self.raiz_aproximada,
                    self.raiz_aproximada,
                    'md',
                    markersize=12,
                    label=f'Punto Fijo ≈ {self.raiz_aproximada:.6f}'
                )
            
            self.ax.set_xlabel('x')
            self.ax.set_ylabel('y')
            self.ax.set_title('Método de Punto Fijo', fontweight='bold')
            self.ax.legend()
            self.ax.grid(True, alpha=0.3)
            
            self.canvas.draw()
        except Exception as e:
            messagebox.showerror("Error al graficar", str(e), parent=self)
