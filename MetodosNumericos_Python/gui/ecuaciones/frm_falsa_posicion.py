"""
Formulario para el método de Falsa Posición.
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

from backend.ecuaciones import falsa_posicion
from backend.utils import parse_function, validar_entradas


class FormularioFalsaPosicion(tk.Toplevel):
    """Formulario para el método de falsa posición."""
    
    def __init__(self, parent):
        super().__init__(parent)
        
        self.title("Método de Falsa Posición")
        self.geometry("1400x800")
        self.configure(bg='#f5f5f5')
        
        self.raiz_aproximada = 0
        self.transient(parent)
        self.grab_set()
        
        self.crear_widgets()
        
    def crear_widgets(self):
        """Crea widgets del formulario."""
        main_container = ttk.Frame(self)
        main_container.pack(fill='both', expand=True, padx=10, pady=10)
        
        # INPUTS
        frame_izq = ttk.LabelFrame(main_container, text="Parámetros", padding=15)
        frame_izq.pack(side='left', fill='y', padx=(0, 10))
        
        ttk.Label(frame_izq, text="Falsa Posición", font=('Segoe UI', 16, 'bold')).pack(pady=(0, 20))
        
        ttk.Label(frame_izq, text="Función f(x):").pack(anchor='w', pady=(10, 5))
        self.txt_funcion = ttk.Entry(frame_izq, width=45, font=('Consolas', 10))
        self.txt_funcion.pack(pady=5)
        self.txt_funcion.insert(0, "x**3 - 2*x - 5")
        
        ttk.Label(frame_izq, text="Límite inferior (xl):").pack(anchor='w', pady=(10, 5))
        self.txt_xl = ttk.Entry(frame_izq, width=25)
        self.txt_xl.pack(pady=5)
        self.txt_xl.insert(0, "2")
        
        ttk.Label(frame_izq, text="Límite superior (xu):").pack(anchor='w', pady=(10, 5))
        self.txt_xu = ttk.Entry(frame_izq, width=25)
        self.txt_xu.pack(pady=5)
        self.txt_xu.insert(0, "3")
        
        ttk.Label(frame_izq, text="Error máximo (%):").pack(anchor='w', pady=(10, 5))
        self.txt_error = ttk.Entry(frame_izq, width=25)
        self.txt_error.pack(pady=5)
        self.txt_error.insert(0, "0.001")
        
        ttk.Label(frame_izq, text="Iteraciones máx:").pack(anchor='w', pady=(10, 5))
        self.txt_iter = ttk.Entry(frame_izq, width=25)
        self.txt_iter.pack(pady=5)
        self.txt_iter.insert(0, "100")
        
        # Botones
        frame_botones = ttk.Frame(frame_izq)
        frame_botones.pack(pady=30)
        
        ttk.Button(frame_botones, text="▶ Calcular", command=self.calcular, width=15).grid(row=0, column=0, padx=5, pady=5)
        ttk.Button(frame_botones, text="Exportar Excel", command=self.exportar, width=15).grid(row=0, column=1, padx=5, pady=5)
        ttk.Button(frame_botones, text="✕ Cerrar", command=self.destroy, width=15).grid(row=1, column=0, columnspan=2, pady=5)
        
        # RESULTADOS
        frame_der = ttk.Frame(main_container)
        frame_der.pack(side='right', fill='both', expand=True)
        
        frame_tabla = ttk.LabelFrame(frame_der, text="Iteraciones", padding=10)
        frame_tabla.pack(fill='both', expand=False, pady=(0, 10))
        
        scrollbar = ttk.Scrollbar(frame_tabla)
        scrollbar.pack(side='right', fill='y')
        
        self.tabla = ttk.Treeview(
            frame_tabla,
            columns=('i', 'xl', 'xr', 'xu', 'f(xl)', 'f(xr)', 'error'),
            show='headings',
            height=10,
            yscrollcommand=scrollbar.set
        )
        scrollbar.config(command=self.tabla.yview)
        
        for col in ('i', 'xl', 'xr', 'xu', 'f(xl)', 'f(xr)', 'error'):
            self.tabla.heading(col, text=col)
            self.tabla.column(col, width=100, anchor='center')
        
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
        """Ejecuta falsa posición."""
        for item in self.tabla.get_children():
            self.tabla.delete(item)
        
        funcion = self.txt_funcion.get()
        valido, mensaje = validar_entradas(
            self.txt_xl.get(),
            self.txt_xu.get(),
            self.txt_error.get(),
            self.txt_iter.get()
        )
        
        if not valido:
            messagebox.showerror("Error", mensaje)
            return
        
        try:
            xl = float(self.txt_xl.get())
            xu = float(self.txt_xu.get())
            error_max = float(self.txt_error.get())
            max_iter = int(self.txt_iter.get())
            
            exito, raiz, iteraciones = falsa_posicion(funcion, xl, xu, error_max, max_iter)
            
            for iter in iteraciones:
                self.tabla.insert('', 'end', values=(
                    iter.i,
                    f"{iter.xl:.6f}",
                    f"{iter.xr:.6f}",
                    f"{iter.xu:.6f}",
                    f"{iter.fl:.6f}",
                    f"{iter.fr:.6f}",
                    f"{iter.error:.6f}"
                ))
            
            self.raiz_aproximada = raiz
            self.graficar()
            
            if exito:
                messagebox.showinfo(
                    "Resultado",
                    f"✓ Raíz: x = {raiz:.8f}\nIteraciones: {len(iteraciones)}",
                    parent=self
                )
            else:
                messagebox.showwarning("Advertencia", f"Mejor aproximación: {raiz:.8f}", parent=self)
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
                'titulo_metodo': 'MÉTODO DE FALSA POSICIÓN',
                'parametros': {
                    'Función': self.txt_funcion.get(),
                    'Límite inferior (xl)': self.txt_xl.get(),
                    'Límite superior (xu)': self.txt_xu.get(),
                    'Error máximo (%)': self.txt_error.get(),
                    'Iteraciones máximas': self.txt_iter.get()
                },
                'resultados': {
                    'Raíz aproximada': f"{self.raiz_aproximada:.10f}" if hasattr(self, 'raiz_aproximada') else "N/A",
                    'Iteraciones realizadas': len(data)
                }
            }
            
            if exportar_excel_completo(data, headers, metadata=metadata, figura=self.figura):
                messagebox.showinfo("Éxito", "Datos exportados correctamente")
                
        except Exception as e:
            messagebox.showerror("Error", f"Error al exportar: {str(e)}")

    
    def graficar(self):
        """Grafica función."""
        try:
            funcion_str = self.txt_funcion.get()
            xl = float(self.txt_xl.get())
            xu = float(self.txt_xu.get())
            f = parse_function(funcion_str)
            
            rango = abs(xu - xl) * 0.3
            x = np.linspace(xl - rango, xu + rango, 500)
            y = np.array([f(xi) for xi in x])
            
            self.ax.clear()
            self.ax.plot(x, y, 'b-', linewidth=2, label='f(x)')
            self.ax.axhline(0, color='k', linestyle='--', linewidth=1)
            self.ax.plot(xl, f(xl), 'ro', markersize=10, label=f'xl={xl}')
            self.ax.plot(xu, f(xu), 'go', markersize=10, label=f'xu={xu}')
            
            if self.raiz_aproximada != 0:
                self.ax.plot(self.raiz_aproximada, f(self.raiz_aproximada), 
                           'md', markersize=12, label=f'Raíz≈{self.raiz_aproximada:.4f}')
            
            self.ax.set_xlabel('x')
            self.ax.set_ylabel('f(x)')
            self.ax.set_title(f'Falsa Posición: {funcion_str}', fontweight='bold')
            self.ax.legend()
            self.ax.grid(True, alpha=0.3)
            
            self.canvas.draw()
        except Exception as e:
            pass
