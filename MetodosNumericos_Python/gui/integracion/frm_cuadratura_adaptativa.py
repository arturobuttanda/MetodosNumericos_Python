"""
Formulario para Cuadratura Adaptativa Simpson 1/3.
Basado en la estructura del C# pero simplificado para Tkinter.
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

from backend.integracion import cuadratura_adaptativa
from backend.utils import parse_function


class FormularioCuadraturaAdaptativa(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Cuadratura Adaptativa Simpson 1/3")
        self.geometry("1200x800")
        self.resizable(True, True)
        
        self.transient(parent)
        self.grab_set()
        
        self.crear_interfaz()
    
    def crear_interfaz(self):
        """Crea la interfaz principal."""
        # Frame principal con dos columnas
        main = ttk.Frame(self, padding=10)
        main.pack(fill='both', expand=True)
        
        # COLUMNA IZQUIERDA: Parametros
        left = ttk.LabelFrame(main, text="Parametros", padding=15)
        left.pack(side='left', fill='y', padx=(0, 10))
        
        ttk.Label(left, text="Cuadratura Adaptativa Simpson 1/3", 
                 font=('Arial', 12, 'bold')).pack()
        
        # Funcion
        ttk.Label(left, text="Funcion f(x):").pack(anchor='w', pady=(15, 5))
        self.txt_funcion = ttk.Entry(left, width=30)
        self.txt_funcion.pack(pady=5)
        self.txt_funcion.insert(0, "cos(x)")
        
        # Limite a
        ttk.Label(left, text="Limite inferior (a):").pack(anchor='w', pady=(10, 5))
        self.txt_a = ttk.Entry(left, width=30)
        self.txt_a.pack(pady=5)
        self.txt_a.insert(0, "0")
        
        # Limite b
        ttk.Label(left, text="Limite superior (b):").pack(anchor='w', pady=(10, 5))
        self.txt_b = ttk.Entry(left, width=30)
        self.txt_b.pack(pady=5)
        self.txt_b.insert(0, "1")
        
        # Tolerancia
        ttk.Label(left, text="Tolerancia:").pack(anchor='w', pady=(10, 5))
        self.txt_tol = ttk.Entry(left, width=30)
        self.txt_tol.pack(pady=5)
        self.txt_tol.insert(0, "0.00001")
        
        # Max recursion
        ttk.Label(left, text="Max. recursiones:").pack(anchor='w', pady=(10, 5))
        self.txt_max_rec = ttk.Entry(left, width=30)
        self.txt_max_rec.pack(pady=5)
        self.txt_max_rec.insert(0, "20")
        
        # Botones
        btn_frame = ttk.Frame(left)
        btn_frame.pack(pady=20)
        ttk.Button(btn_frame, text="Calcular", command=self.calcular).pack(pady=5)
        ttk.Button(btn_frame, text="Graficar", command=self.graficar_manual).pack(pady=5)
        ttk.Button(btn_frame, text="Exportar Excel", command=self.exportar).pack(pady=5)
        ttk.Button(btn_frame, text="Cerrar", command=self.destroy).pack(pady=5)
        
        # COLUMNA DERECHA: Resultados
        right = ttk.Frame(main)
        right.pack(side='right', fill='both', expand=True)
        
        # Tabla
        self.crear_tabla(right)
        
        # Resultado
        self.crear_resultado(right)
        
        # Grafica
        self.crear_grafica(right)
    
    def crear_tabla(self, parent):
        """Crea la tabla de segmentos."""
        frame = ttk.LabelFrame(parent, text="Tabla de Segmentos", padding=5)
        frame.pack(fill='both', expand=False, pady=(0, 5))
        
        # Frame para scrollbars
        tree_frame = ttk.Frame(frame)
        tree_frame.pack(fill='both', expand=True)
        
        vsb = ttk.Scrollbar(tree_frame, orient='vertical')
        vsb.pack(side='right', fill='y')
        
        hsb = ttk.Scrollbar(tree_frame, orient='horizontal')
        hsb.pack(side='bottom', fill='x')
        
        # Treeview - usando nombre simple: self.tree
        self.tree = ttk.Treeview(
            tree_frame,
            columns=('Intervalo', 'Longitud', 'Valor', 'Error', 'Nivel'),
            height=7,
            yscrollcommand=vsb.set,
            xscrollcommand=hsb.set
        )
        
        vsb.config(command=self.tree.yview)
        hsb.config(command=self.tree.xview)
        
        # Configurar columnas
        self.tree.column('#0', width=30, anchor='center')
        self.tree.heading('#0', text='#')
        
        self.tree.column('Intervalo', width=120, anchor='center')
        self.tree.heading('Intervalo', text='Intervalo')
        
        self.tree.column('Longitud', width=80, anchor='center')
        self.tree.heading('Longitud', text='Longitud')
        
        self.tree.column('Valor', width=100, anchor='center')
        self.tree.heading('Valor', text='Valor')
        
        self.tree.column('Error', width=90, anchor='center')
        self.tree.heading('Error', text='Error')
        
        self.tree.column('Nivel', width=50, anchor='center')
        self.tree.heading('Nivel', text='Nivel')
        
        self.tree.pack(fill='both', expand=True)
    
    def crear_resultado(self, parent):
        """Crea el area de resultados."""
        frame = ttk.LabelFrame(parent, text="Resultado", padding=5)
        frame.pack(fill='x', pady=(0, 5))
        
        self.txt_resultado = tk.Text(frame, height=3, width=50, wrap='word')
        self.txt_resultado.pack(fill='both', expand=True)
        self.txt_resultado.insert('1.0', "Haga clic en Calcular para ver resultados")
        self.txt_resultado.config(state='disabled')
    
    def crear_grafica(self, parent):
        """Crea el area de la grafica."""
        frame = ttk.LabelFrame(parent, text="Visualizacion", padding=5)
        frame.pack(fill='both', expand=True)
        
        self.fig = Figure(figsize=(6, 4), dpi=80)
        self.ax = self.fig.add_subplot(111)
        
        self.canvas = FigureCanvasTkAgg(self.fig, master=frame)
        self.canvas.get_tk_widget().pack(fill='both', expand=True)
    
    def calcular(self):
        """Calcula la integral adaptativa."""
        try:
            funcion_str = self.txt_funcion.get().strip()
            if not funcion_str:
                messagebox.showerror("Error", "Ingrese una funcion")
                return
            
            a = float(self.txt_a.get())
            b = float(self.txt_b.get())
            tol = float(self.txt_tol.get())
            max_rec = int(self.txt_max_rec.get())
            
            if a >= b:
                messagebox.showerror("Error", "a debe ser menor que b")
                return
            
            if tol <= 0:
                messagebox.showerror("Error", "Tolerancia debe ser positiva")
                return
            
            # Calcular
            integral, segmentos, subdivisiones = cuadratura_adaptativa(
                funcion_str, a, b, tolerancia=tol, max_recursion=max_rec
            )
            
            # Mostrar tabla
            self.mostrar_tabla(segmentos)
            
            # Mostrar resultado
            error_total = sum(s.error for s in segmentos)
            texto = f"Integral: {integral:.10f}\n"
            texto += f"Error: {error_total:.10e}\n"
            texto += f"Segmentos: {len(segmentos)}"
            
            self.txt_resultado.config(state='normal')
            self.txt_resultado.delete('1.0', 'end')
            self.txt_resultado.insert('1.0', texto)
            self.txt_resultado.config(state='disabled')
            
            # Graficar
            self.graficar(funcion_str, a, b, integral, segmentos)
            
            # Guardar resultados para exportación
            self.integral_final = integral
            
            messagebox.showinfo("Exito", f"Integral: {integral:.10f}\nSegmentos: {len(segmentos)}")
            
        except Exception as e:
            messagebox.showerror("Error", str(e))
    
    def mostrar_tabla(self, segmentos):
        """Muestra los segmentos en la tabla."""
        # Limpiar tabla
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Ordenar segmentos
        segs_ord = sorted(segmentos, key=lambda s: s.a)
        
        # Insertar filas
        for i, seg in enumerate(segs_ord, 1):
            self.tree.insert('', 'end', text=str(i), values=[
                f"[{seg.a:.4f}, {seg.b:.4f}]",
                f"{seg.b - seg.a:.6f}",
                f"{seg.valor:.8f}",
                f"{seg.error:.2e}",
                str(seg.nivel)
            ])
    
    def graficar_manual(self):
        """Grafica sin guardar resultados."""
        try:
            funcion_str = self.txt_funcion.get().strip()
            a = float(self.txt_a.get())
            b = float(self.txt_b.get())
            tol = float(self.txt_tol.get())
            max_rec = int(self.txt_max_rec.get())
            
            integral, segmentos, _ = cuadratura_adaptativa(
                funcion_str, a, b, tolerancia=tol, max_recursion=max_rec
            )
            self.graficar(funcion_str, a, b, integral, segmentos)
        except Exception as e:
            messagebox.showerror("Error", str(e))
    
    def graficar(self, funcion_str, a, b, integral, segmentos):
        """Grafica los resultados."""
        try:
            f = parse_function(funcion_str)
            
            # Rango
            extra = abs(b - a) * 0.1
            x_min, x_max = a - extra, b + extra
            
            x = np.linspace(x_min, x_max, 500)
            y = np.array([f(xi) for xi in x])
            
            self.ax.clear()
            
            # Colores por nivel
            colores = ['#00ff00', '#ffff00', '#ffa500', '#ff0000', '#8b008b']
            
            # Graficar funcion
            self.ax.plot(x, y, 'k-', linewidth=2.5, label=f'f(x)={funcion_str}', zorder=5)
            
            # Graficar segmentos por nivel
            seg_nivel = {}
            for seg in segmentos:
                if seg.nivel not in seg_nivel:
                    seg_nivel[seg.nivel] = []
                seg_nivel[seg.nivel].append(seg)
            
            for nivel in sorted(seg_nivel.keys()):
                color = colores[min(nivel, len(colores)-1)]
                for seg in seg_nivel[nivel]:
                    x_seg = np.linspace(seg.a, seg.b, 50)
                    y_seg = np.array([f(xi) for xi in x_seg])
                    self.ax.fill_between(x_seg, 0, y_seg, alpha=0.4, color=color, zorder=2)
            
            # Limites
            self.ax.axvline(a, color='red', linestyle='--', alpha=0.7, zorder=1)
            self.ax.axvline(b, color='red', linestyle='--', alpha=0.7, zorder=1)
            self.ax.axhline(0, color='gray', linestyle='-', linewidth=0.5, zorder=0)
            
            self.ax.set_xlabel('x', fontweight='bold')
            self.ax.set_ylabel('f(x)', fontweight='bold')
            self.ax.set_title(f'Cuadratura Adaptativa - Integral ~ {integral:.6f}', fontweight='bold')
            self.ax.grid(True, alpha=0.3)
            self.ax.margins(0.05)
            
            self.fig.tight_layout()
            self.canvas.draw()
            
        except Exception as e:
            messagebox.showerror("Error al graficar", str(e))

    def exportar(self):
        """Exporta los resultados a Excel con información completa."""
        try:
            if not hasattr(self, 'tabla') or not self.tabla.get_children():
                messagebox.showwarning("Advertencia", "No hay datos para exportar")
                return
                
            from backend.export_utils import exportar_excel_completo, extraer_datos_treeview, obtener_headers_treeview
            
            data = extraer_datos_treeview(self.tabla)
            headers = obtener_headers_treeview(self.tabla)
            
            # Calcular error total de los segmentos
            error_total = sum(float(row[3]) for row in data) if data else 0
            
            metadata = {
                'titulo_metodo': 'CUADRATURA ADAPTATIVA DE SIMPSON 1/3',
                'parametros': {
                    'Función': self.txt_funcion.get(),
                    'Límite inferior (a)': self.txt_a.get(),
                    'Límite superior (b)': self.txt_b.get(),
                    'Tolerancia': self.txt_tol.get(),
                    'Recursiones máximas': self.txt_max_rec.get()
                },
                'resultados': {
                    'Integral aproximada': f"{self.integral_final:.12f}" if hasattr(self, 'integral_final') else "N/A",
                    'Error total estimado': f"{error_total:.6e}",
                    'Número de segmentos': len(data)
                }
            }
            
            if exportar_excel_completo(data, headers, metadata=metadata, figura=self.fig):
                messagebox.showinfo("Éxito", "Datos exportados correctamente")
                
        except Exception as e:
            messagebox.showerror("Error", f"Error al exportar: {str(e)}")

        

