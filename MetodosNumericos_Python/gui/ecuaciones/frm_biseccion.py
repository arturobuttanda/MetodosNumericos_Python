"""
Formulario para el método de bisección.

Equivalente a fmrBiseccion.cs del programa original.
"""

import tkinter as tk
from tkinter import ttk, messagebox
import sys
import os

# Agregar el directorio raíz al path para imports
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

# Importar matplotlib para gráficas
import matplotlib
matplotlib.use('TkAgg')
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import numpy as np

from backend.ecuaciones import biseccion
from backend.utils import parse_function, validar_entradas


class FormularioBiseccion(tk.Toplevel):
    """Formulario para el método de bisección."""
    
    def __init__(self, parent):
        super().__init__(parent)
        
        self.title("Método de Bisección")
        self.geometry("1400x800")
        self.configure(bg='#f5f5f5')
        
        self.raiz_aproximada = 0
        
        # Bloquear interacción con ventana principal
        self.transient(parent)
        self.grab_set()
        
        self.crear_widgets()
        
    def crear_widgets(self):
        """Crea todos los widgets del formulario."""
        # Frame principal con dos columnas
        main_container = ttk.Frame(self)
        main_container.pack(fill='both', expand=True, padx=10, pady=10)
        
        # ===== COLUMNA IZQUIERDA: INPUTS =====
        frame_izq = ttk.LabelFrame(main_container, text="Parámetros de Entrada", padding=15)
        frame_izq.pack(side='left', fill='y', padx=(0, 10))
        
        # Título
        ttk.Label(frame_izq, text="Método de Bisección", font=('Segoe UI', 16, 'bold')).pack(pady=(0, 20))
        
        # Input función
        ttk.Label(frame_izq, text="Función f(x):", font=('Segoe UI', 10)).pack(anchor='w', pady=(10, 5))
        self.txt_funcion = ttk.Entry(frame_izq, width=45, font=('Consolas', 10))
        self.txt_funcion.pack(pady=5)
        self.txt_funcion.insert(0, "x**3 - 2*x - 5")
        
        # Input a
        ttk.Label(frame_izq, text="Límite inferior (a):", font=('Segoe UI', 10)).pack(anchor='w', pady=(10, 5))
        self.txt_a = ttk.Entry(frame_izq, width=25, font=('Consolas', 10))
        self.txt_a.pack(pady=5)
        self.txt_a.insert(0, "2")
        
        # Input b
        ttk.Label(frame_izq, text="Límite superior (b):", font=('Segoe UI', 10)).pack(anchor='w', pady=(10, 5))
        self.txt_b = ttk.Entry(frame_izq, width=25, font=('Consolas', 10))
        self.txt_b.pack(pady=5)
        self.txt_b.insert(0, "3")
        
        # Input error
        ttk.Label(frame_izq, text="Error máximo (%):", font=('Segoe UI', 10)).pack(anchor='w', pady=(10, 5))
        self.txt_error = ttk.Entry(frame_izq, width=25, font=('Consolas', 10))
        self.txt_error.pack(pady=5)
        self.txt_error.insert(0, "0.001")
        
        # Input iteraciones
        ttk.Label(frame_izq, text="Iteraciones máximas:", font=('Segoe UI', 10)).pack(anchor='w', pady=(10, 5))
        self.txt_iter = ttk.Entry(frame_izq, width=25, font=('Consolas', 10))
        self.txt_iter.pack(pady=5)
        self.txt_iter.insert(0, "100")
        
        # Botones
        frame_botones = ttk.Frame(frame_izq)
        frame_botones.pack(pady=30)
        
        ttk.Button(frame_botones, text="▶ Calcular", command=self.calcular, width=15).grid(row=0, column=0, padx=5, pady=5)
        ttk.Button(frame_botones, text="📊 Graficar", command=self.graficar, width=15).grid(row=0, column=1, padx=5, pady=5)
        ttk.Button(frame_botones, text="Exportar Excel", command=self.exportar, width=15).grid(row=1, column=0, padx=5, pady=5)
        ttk.Button(frame_botones, text="✕ Cerrar", command=self.destroy, width=15).grid(row=1, column=1, padx=5, pady=5)
        
        # ===== COLUMNA DERECHA: RESULTADOS =====
        frame_der = ttk.Frame(main_container)
        frame_der.pack(side='right', fill='both', expand=True)
        
        # Tabla de resultados
        frame_tabla = ttk.LabelFrame(frame_der, text="Iteraciones", padding=10)
        frame_tabla.pack(fill='both', expand=False, pady=(0, 10))
        
        # Scrollbar para la tabla
        scrollbar = ttk.Scrollbar(frame_tabla)
        scrollbar.pack(side='right', fill='y')
        
        self.tabla = ttk.Treeview(
            frame_tabla,
            columns=('i', 'a', 'c', 'b', 'f(a)', 'f(c)', 'f(b)', 'error'),
            show='headings',
            height=10,
            yscrollcommand=scrollbar.set
        )
        scrollbar.config(command=self.tabla.yview)
        
        # Configurar columnas
        columnas = {
            'i': ('i', 40),
            'a': ('a', 100),
            'c': ('c (xr)', 100),
            'b': ('b', 100),
            'f(a)': ('f(a)', 100),
            'f(c)': ('f(c)', 100),
            'f(b)': ('f(b)', 100),
            'error': ('Error %', 100)
        }
        
        for col_id, (texto, ancho) in columnas.items():
            self.tabla.heading(col_id, text=texto)
            self.tabla.column(col_id, width=ancho, anchor='center')
        
        self.tabla.pack(fill='both', expand=True)
        
        # Área de gráfica
        frame_grafica = ttk.LabelFrame(frame_der, text="Gráfica de la Función", padding=10)
        frame_grafica.pack(fill='both', expand=True)
        
        self.figura = Figure(figsize=(8, 5), dpi=100)
        self.ax = self.figura.add_subplot(111)
        self.ax.set_title("Método de Bisección")
        self.ax.set_xlabel("x")
        self.ax.set_ylabel("f(x)")
        self.ax.grid(True, alpha=0.3)
        
        self.canvas = FigureCanvasTkAgg(self.figura, master=frame_grafica)
        self.canvas.get_tk_widget().pack(fill='both', expand=True)
        
    def calcular(self):
        """Ejecuta el método de bisección."""
        # Limpiar tabla
        for item in self.tabla.get_children():
            self.tabla.delete(item)
        
        # Obtener valores
        funcion = self.txt_funcion.get()
        
        # Validar entradas
        valido, mensaje = validar_entradas(
            self.txt_a.get(),
            self.txt_b.get(),
            self.txt_error.get(),
            self.txt_iter.get()
        )
        
        if not valido:
            messagebox.showerror("Error de Validación", mensaje)
            return
        
        try:
            a = float(self.txt_a.get())
            b = float(self.txt_b.get())
            error_max = float(self.txt_error.get())
            max_iter = int(self.txt_iter.get())
            
            # Ejecutar método
            exito, raiz, iteraciones = biseccion(funcion, a, b, error_max, max_iter)
            
            # Llenar tabla
            for iter in iteraciones:
                self.tabla.insert('', 'end', values=(
                    iter.i,
                    f"{iter.a:.6f}",
                    f"{iter.c:.6f}",
                    f"{iter.b:.6f}",
                    f"{iter.fa:.6f}",
                    f"{iter.fc:.6f}",
                    f"{iter.fb:.6f}",
                    f"{iter.error:.6f}"
                ))
            
            self.raiz_aproximada = raiz
            self.graficar()
            
            # Mostrar resultado
            if exito:
                messagebox.showinfo(
                    "Resultado",
                    f"✓ Solución encontrada\n\nRaíz aproximada: x = {raiz:.8f}\nIteraciones: {len(iteraciones)}",
                    parent=self
                )
            else:
                messagebox.showwarning(
                    "Advertencia",
                    f"No se alcanzó la precisión requerida en las {max_iter} iteraciones.\n\nMejor aproximación: x = {raiz:.8f}",
                    parent=self
                )
                
        except Exception as e:
            messagebox.showerror(
                "Error",
                f"Error al ejecutar el método:\n\n{str(e)}",
                parent=self
            )

    def exportar(self):
        """Exporta los resultados a Excel con información completa."""
        try:
            if not hasattr(self, 'tabla') or not self.tabla.get_children():
                messagebox.showwarning("Advertencia", "No hay datos para exportar")
                return
                
            from backend.export_utils import exportar_excel_completo, extraer_datos_treeview, obtener_headers_treeview
            
            # Extraer datos de la tabla
            data = extraer_datos_treeview(self.tabla)
            headers = obtener_headers_treeview(self.tabla)
            
            # Construir metadata con parámetros y resultados
            metadata = {
                'titulo_metodo': 'MÉTODO DE BISECCIÓN',
                'parametros': {
                    'Función': self.txt_funcion.get(),
                    'Límite inferior (a)': self.txt_a.get(),
                    'Límite superior (b)': self.txt_b.get(),
                    'Error máximo': self.txt_error.get(),
                    'Iteraciones máximas': self.txt_iter.get()
                },
                'resultados': {
                    'Raíz aproximada': f"{self.raiz_aproximada:.10f}" if hasattr(self, 'raiz_aproximada') else "N/A",
                    'Iteraciones realizadas': len(data),
                    'Convergencia': 'Exitosa' if hasattr(self, 'raiz_aproximada') else 'N/A'
                }
            }
            
            if exportar_excel_completo(data, headers, metadata=metadata, figura=self.figura):
                messagebox.showinfo("Éxito", "Datos exportados correctamente")
                
        except Exception as e:
            messagebox.showerror("Error", f"Error al exportar: {str(e)}")

    
    def graficar(self):
        """Grafica la función y marca puntos importantes."""
        try:
            funcion_str = self.txt_funcion.get()
            a = float(self.txt_a.get())
            b = float(self.txt_b.get())
            
            f = parse_function(funcion_str)
            
            # Generar puntos
            rango = abs(b - a) * 0.3
            x = np.linspace(a - rango, b + rango, 500)
            y = np.array([f(xi) for xi in x])
            
            # Limpiar y graficar
            self.ax.clear()
            self.ax.plot(x, y, 'b-', linewidth=2, label='f(x)')
            self.ax.axhline(0, color='k', linestyle='--', linewidth=1, alpha=0.5)
            self.ax.axvline(a, color='r', linestyle=':', linewidth=1, alpha=0.3)
            self.ax.axvline(b, color='g', linestyle=':', linewidth=1, alpha=0.3)
            
            # Marcar puntos
            self.ax.plot(a, f(a), 'ro', markersize=10, label=f'a = {a}', zorder=5)
            self.ax.plot(b, f(b), 'go', markersize=10, label=f'b = {b}', zorder=5)
            
            if self.raiz_aproximada != 0:
                self.ax.plot(
                    self.raiz_aproximada,
                    f(self.raiz_aproximada),
                    'md',
                    markersize=14,
                    label=f'Raíz ≈ {self.raiz_aproximada:.4f}',
                    zorder=6
                )
            
            self.ax.set_xlabel('x', fontsize=11)
            self.ax.set_ylabel('f(x)', fontsize=11)
            self.ax.set_title(f'Gráfica: {funcion_str}', fontsize=12, fontweight='bold')
            self.ax.legend(loc='best', fontsize=10)
            self.ax.grid(True, alpha=0.3, linestyle='--')
            
            self.canvas.draw()
            
        except Exception as e:
            messagebox.showerror(
                "Error de Gráfica",
                f"No se pudo graficar la función:\n\n{str(e)}",
                parent=self
            )
