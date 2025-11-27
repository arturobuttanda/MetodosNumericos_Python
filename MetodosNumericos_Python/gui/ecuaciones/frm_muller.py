"""
Formulario para el método de Müller.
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

from backend.ecuaciones import muller
from backend.utils import parse_function, validar_entradas


class FormularioMuller(tk.Toplevel):
    """Formulario para el método de Müller."""
    
    def __init__(self, parent):
        super().__init__(parent)
        
        self.title("Método de Müller")
        self.geometry("1450x850")
        self.configure(bg='#f5f5f5')
        
        self.raiz_aproximada = 0+0j
        self.x0_inicial = 0+0j
        self.x1_inicial = 0+0j
        self.x2_inicial = 0+0j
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
        
        ttk.Label(frame_izq, text="Método de Müller", font=('Segoe UI', 16, 'bold')).pack(pady=(0, 20))
        
        ttk.Label(frame_izq, text="Función f(x):", font=('Segoe UI', 10)).pack(anchor='w', pady=(10, 5))
        self.txt_funcion = ttk.Entry(frame_izq, width=45, font=('Consolas', 10))
        self.txt_funcion.pack(pady=5)
        self.txt_funcion.insert(0, "x**3 - 13*x - 12")
        
        # x0 (Real e Imaginario)
        ttk.Label(frame_izq, text="Punto x₀:", font=('Segoe UI', 10, 'bold')).pack(anchor='w', pady=(15, 5))
        frame_x0 = ttk.Frame(frame_izq)
        frame_x0.pack(fill='x', pady=5)
        
        ttk.Label(frame_x0, text="Real:", font=('Segoe UI', 9)).pack(side='left', padx=(0, 5))
        self.txt_x0_real = ttk.Entry(frame_x0, width=15, font=('Consolas', 10))
        self.txt_x0_real.pack(side='left', padx=5)
        self.txt_x0_real.insert(0, "4.5")
        
        ttk.Label(frame_x0, text="Imag:", font=('Segoe UI', 9)).pack(side='left', padx=(10, 5))
        self.txt_x0_imag = ttk.Entry(frame_x0, width=15, font=('Consolas', 10))
        self.txt_x0_imag.pack(side='left', padx=5)
        self.txt_x0_imag.insert(0, "0")
        
        # x1 (Real e Imaginario)
        ttk.Label(frame_izq, text="Punto x₁:", font=('Segoe UI', 10, 'bold')).pack(anchor='w', pady=(10, 5))
        frame_x1 = ttk.Frame(frame_izq)
        frame_x1.pack(fill='x', pady=5)
        
        ttk.Label(frame_x1, text="Real:", font=('Segoe UI', 9)).pack(side='left', padx=(0, 5))
        self.txt_x1_real = ttk.Entry(frame_x1, width=15, font=('Consolas', 10))
        self.txt_x1_real.pack(side='left', padx=5)
        self.txt_x1_real.insert(0, "5.5")
        
        ttk.Label(frame_x1, text="Imag:", font=('Segoe UI', 9)).pack(side='left', padx=(10, 5))
        self.txt_x1_imag = ttk.Entry(frame_x1, width=15, font=('Consolas', 10))
        self.txt_x1_imag.pack(side='left', padx=5)
        self.txt_x1_imag.insert(0, "0")
        
        # x2 (Real e Imaginario)
        ttk.Label(frame_izq, text="Punto x₂:", font=('Segoe UI', 10, 'bold')).pack(anchor='w', pady=(10, 5))
        frame_x2 = ttk.Frame(frame_izq)
        frame_x2.pack(fill='x', pady=5)
        
        ttk.Label(frame_x2, text="Real:", font=('Segoe UI', 9)).pack(side='left', padx=(0, 5))
        self.txt_x2_real = ttk.Entry(frame_x2, width=15, font=('Consolas', 10))
        self.txt_x2_real.pack(side='left', padx=5)
        self.txt_x2_real.insert(0, "5.0")
        
        ttk.Label(frame_x2, text="Imag:", font=('Segoe UI', 9)).pack(side='left', padx=(10, 5))
        self.txt_x2_imag = ttk.Entry(frame_x2, width=15, font=('Consolas', 10))
        self.txt_x2_imag.pack(side='left', padx=5)
        self.txt_x2_imag.insert(0, "0")
        
        ttk.Label(frame_izq, text="Error máximo:", font=('Segoe UI', 10)).pack(anchor='w', pady=(15, 5))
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
            text="Nota: Puede encontrar raíces complejas.\nDejar parte imaginaria en 0 para reales.",
            font=('Segoe UI', 9, 'italic'),
            foreground='#555'
        )
        nota.pack(pady=15)
        
        # Botones
        frame_botones = ttk.Frame(frame_izq)
        frame_botones.pack(pady=20)
        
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
            columns=('i', 'x0', 'x1', 'x2', 'raiz', 'error'),
            show='headings',
            height=10,
            yscrollcommand=scrollbar.set
        )
        scrollbar.config(command=self.tabla.yview)
        
        columnas = {
            'i': ('i', 40),
            'x0': ('x₀', 120),
            'x1': ('x₁', 120),
            'x2': ('x₂', 120),
            'raiz': ('Raíz', 140),
            'error': ('Error', 120)
        }
        
        for col_id, (texto, ancho) in columnas.items():
            self.tabla.heading(col_id, text=texto)
            self.tabla.column(col_id, width=ancho, anchor='center')
        
        self.tabla.pack(fill='both', expand=True)
        
        # Gráfica
        frame_grafica = ttk.LabelFrame(frame_der, text="Gráfica (Parte Real)", padding=10)
        frame_grafica.pack(fill='both', expand=True)
        
        self.figura = Figure(figsize=(8, 5), dpi=100)
        self.ax = self.figura.add_subplot(111)
        self.ax.grid(True, alpha=0.3)
        
        self.canvas = FigureCanvasTkAgg(self.figura, master=frame_grafica)
        self.canvas.get_tk_widget().pack(fill='both', expand=True)
    
    def formato_complejo(self, c):
        """Formatea un número complejo para mostrar."""
        if abs(c.imag) < 1e-10:
            return f"{c.real:.6f}"
        elif c.imag >= 0:
            return f"{c.real:.6f}+{c.imag:.6f}i"
        else:
            return f"{c.real:.6f}{c.imag:.6f}i"
        
    def calcular(self):
        """Ejecuta el método de Müller."""
        for item in self.tabla.get_children():
            self.tabla.delete(item)
        
        funcion = self.txt_funcion.get()
        
        # Validar inputs numéricos
        try:
            x0_real = float(self.txt_x0_real.get())
            x0_imag = float(self.txt_x0_imag.get())
            x1_real = float(self.txt_x1_real.get())
            x1_imag = float(self.txt_x1_imag.get())
            x2_real = float(self.txt_x2_real.get())
            x2_imag = float(self.txt_x2_imag.get())
            error_max = float(self.txt_error.get())
            max_iter = int(self.txt_iter.get())
        except ValueError:
            messagebox.showerror("Error", "Por favor ingrese valores numéricos válidos")
            return
        
        try:
            x0 = complex(x0_real, x0_imag)
            x1 = complex(x1_real, x1_imag)
            x2 = complex(x2_real, x2_imag)
            
            self.x0_inicial = x0
            self.x1_inicial = x1
            self.x2_inicial = x2
            
            exito, raiz, iteraciones = muller(funcion, x0, x1, x2, error_max, max_iter)
            
            for iter in iteraciones:
                self.tabla.insert('', 'end', values=(
                    iter.i,
                    self.formato_complejo(iter.x0),
                    self.formato_complejo(iter.x1),
                    self.formato_complejo(iter.x2),
                    self.formato_complejo(iter.raiz),
                    f"{abs(iter.error):.8f}"
                ))
            
            self.raiz_aproximada = raiz
            self.graficar()
            
            raiz_str = self.formato_complejo(raiz)
            
            if exito:
                messagebox.showinfo(
                    "Resultado",
                    f"✓ Solución encontrada\n\nRaíz: x = {raiz_str}\nIteraciones: {len(iteraciones)}",
                    parent=self
                )
            else:
                messagebox.showwarning(
                    "Advertencia",
                    f"No convergió en {max_iter} iteraciones.\n\nMejor aproximación: {raiz_str}",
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
            
            raiz_str = self.formato_complejo(self.raiz_aproximada) if hasattr(self, 'raiz_aproximada') else "N/A"
            
            metadata = {
                'titulo_metodo': 'MÉTODO DE MÜLLER',
                'parametros': {
                    'Función': self.txt_funcion.get(),
                    'Punto x₀ (Real)': self.txt_x0_real.get(),
                    'Punto x₀ (Imag)': self.txt_x0_imag.get(),
                    'Punto x₁ (Real)': self.txt_x1_real.get(),
                    'Punto x₁ (Imag)': self.txt_x1_imag.get(),
                    'Punto x₂ (Real)': self.txt_x2_real.get(),
                    'Punto x₂ (Imag)': self.txt_x2_imag.get(),
                    'Error máximo': self.txt_error.get(),
                    'Iteraciones máximas': self.txt_iter.get()
                },
                'resultados': {
                    'Raíz aproximada': raiz_str,
                    'Iteraciones realizadas': len(data)
                }
            }
            
            if exportar_excel_completo(data, headers, metadata=metadata, figura=self.figura):
                messagebox.showinfo("Éxito", "Datos exportados correctamente")
                
        except Exception as e:
            messagebox.showerror("Error", f"Error al exportar: {str(e)}")

    
    def graficar(self):
        """Grafica la parte real de la función."""
        try:
            funcion_str = self.txt_funcion.get()
            f = parse_function(funcion_str)
            
            # Calcular rango basado en los puntos
            puntos_reales = [
                self.x0_inicial.real,
                self.x1_inicial.real,
                self.x2_inicial.real,
                self.raiz_aproximada.real
            ]
            
            min_x = min(puntos_reales) - 2
            max_x = max(puntos_reales) + 2
            
            if abs(max_x - min_x) < 5:
                centro = self.raiz_aproximada.real if self.raiz_aproximada != 0 else 0
                min_x = centro - 5
                max_x = centro + 5
            
            x = np.linspace(min_x, max_x, 500)
            y = np.array([f(xi) for xi in x])
            
            self.ax.clear()
            self.ax.plot(x, y, 'b-', linewidth=2, label=f'Re[{funcion_str}]')
            self.ax.axhline(0, color='k', linestyle='--', linewidth=1)
            
            # Plotear puntos iniciales
            self.ax.plot(self.x0_inicial.real, f(self.x0_inicial.real), 'ro', markersize=8, label='x₀')
            self.ax.plot(self.x1_inicial.real, f(self.x1_inicial.real), 'go', markersize=8, label='x₁')
            self.ax.plot(self.x2_inicial.real, f(self.x2_inicial.real), 'mo', markersize=8, label='x₂')
            
            if abs(self.raiz_aproximada) > 1e-10:
                raiz_str = self.formato_complejo(self.raiz_aproximada)
                self.ax.plot(
                    self.raiz_aproximada.real,
                    f(self.raiz_aproximada.real),
                    'yd',
                    markersize=12,
                    label=f'Raíz ≈ {raiz_str}'
                )
            
            self.ax.set_xlabel('x')
            self.ax.set_ylabel('Re[f(x)]')
            self.ax.set_title('Método de Müller (Parte Real)', fontweight='bold')
            self.ax.legend()
            self.ax.grid(True, alpha=0.3)
            
            self.canvas.draw()
        except Exception as e:
            messagebox.showerror("Error al graficar", str(e), parent=self)
