"""
Formulario para Cuadratura Adaptativa Simpson 1/3.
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
    """Formulario para Cuadratura Adaptativa Simpson 1/3."""
    
    def __init__(self, parent):
        super().__init__(parent)
        
        self.title("Cuadratura Adaptativa Simpson 1/3")
        self.geometry("1450x900")
        self.configure(bg='#f5f5f5')
        
        self.transient(parent)
        self.grab_set()
        
        # Variables de instancia inicializadas AQUI EXPLICITAMENTE
        self.tabla = None
        self.txt_resultado = None
        self.fig = None
        self.ax = None
        self.canvas = None
        
        self.crear_widgets()
        
    def crear_widgets(self):
        """Crea widgets."""
        main_container = ttk.Frame(self)
        main_container.pack(fill='both', expand=True, padx=10, pady=10)
        
        # PANEL IZQUIERDO
        frame_izq = ttk.LabelFrame(main_container, text="Parametros", padding=15)
        frame_izq.pack(side='left', fill='y', padx=(0, 10))
        
        ttk.Label(frame_izq, text="Cuadratura Adaptativa\nSimpson 1/3", font=('Segoe UI', 14, 'bold')).pack(pady=(0, 20))
        
        ttk.Label(frame_izq, text="Funcion f(x):", font=('Segoe UI', 10)).pack(anchor='w', pady=(10, 5))
        self.txt_funcion = ttk.Entry(frame_izq, width=40, font=('Consolas', 10))
        self.txt_funcion.pack(pady=5)
        self.txt_funcion.insert(0, "cos(x)")
        
        ttk.Label(frame_izq, text="Limite inferior (a):", font=('Segoe UI', 10)).pack(anchor='w', pady=(10, 5))
        self.txt_a = ttk.Entry(frame_izq, width=25, font=('Consolas', 10))
        self.txt_a.pack(pady=5)
        self.txt_a.insert(0, "0")
        
        ttk.Label(frame_izq, text="Limite superior (b):", font=('Segoe UI', 10)).pack(anchor='w', pady=(10, 5))
        self.txt_b = ttk.Entry(frame_izq, width=25, font=('Consolas', 10))
        self.txt_b.pack(pady=5)
        self.txt_b.insert(0, "1")
        
        ttk.Label(frame_izq, text="Tolerancia:", font=('Segoe UI', 10)).pack(anchor='w', pady=(10, 5))
        self.txt_tolerancia = ttk.Entry(frame_izq, width=25, font=('Consolas', 10))
        self.txt_tolerancia.pack(pady=5)
        self.txt_tolerancia.insert(0, "0.00001")
        
        ttk.Label(frame_izq, text="Max. recursiones:", font=('Segoe UI', 10)).pack(anchor='w', pady=(10, 5))
        self.txt_max_rec = ttk.Entry(frame_izq, width=25, font=('Consolas', 10))
        self.txt_max_rec.pack(pady=5)
        self.txt_max_rec.insert(0, "20")
        
        frame_botones = ttk.Frame(frame_izq)
        frame_botones.pack(pady=20)
        
        ttk.Button(frame_botones, text="Calcular", command=self.calcular, width=18).grid(row=0, column=0, pady=5)
        ttk.Button(frame_botones, text="Graficar", command=self.graficar_manual, width=18).grid(row=1, column=0, pady=5)
        ttk.Button(frame_botones, text="Cerrar", command=self.destroy, width=18).grid(row=2, column=0, pady=5)
        
        # PANEL DERECHO
        frame_der = ttk.Frame(main_container)
        frame_der.pack(side='right', fill='both', expand=True)
        
        # TABLA DE SEGMENTOS
        frame_tabla = ttk.LabelFrame(frame_der, text="Tabla de Segmentos", padding=5)
        frame_tabla.pack(fill='both', expand=False, pady=(0, 5), height=150)
        
        style = ttk.Style()
        style.configure("Tabla.Treeview", rowheight=20, font=('Consolas', 9))
        style.configure("Tabla.Treeview.Heading", font=('Consolas', 9, 'bold'), background='#d0d0d0')
        
        sb_h = ttk.Scrollbar(frame_tabla, orient='horizontal')
        sb_v = ttk.Scrollbar(frame_tabla, orient='vertical')
        
        self.tabla = ttk.Treeview(
            frame_tabla,
            columns=('Intervalo', 'Longitud', 'Valor', 'Error', 'Nivel'),
            height=6,
            style='Tabla.Treeview',
            xscrollcommand=sb_h.set,
            yscrollcommand=sb_v.set
        )
        
        sb_h.config(command=self.tabla.xview)
        sb_v.config(command=self.tabla.yview)
        
        self.tabla.column('#0', width=30, anchor='center')
        self.tabla.heading('#0', text='#')
        
        self.tabla.column('Intervalo', width=120, anchor='center')
        self.tabla.heading('Intervalo', text='Intervalo')
        
        self.tabla.column('Longitud', width=100, anchor='center')
        self.tabla.heading('Longitud', text='Longitud')
        
        self.tabla.column('Valor', width=120, anchor='center')
        self.tabla.heading('Valor', text='Valor')
        
        self.tabla.column('Error', width=100, anchor='center')
        self.tabla.heading('Error', text='Error')
        
        self.tabla.column('Nivel', width=60, anchor='center')
        self.tabla.heading('Nivel', text='Nivel')
        
        sb_h.pack(side='bottom', fill='x')
        sb_v.pack(side='right', fill='y')
        self.tabla.pack(side='left', fill='both', expand=True)
        
        # RESULTADO
        frame_resultado = ttk.LabelFrame(frame_der, text="Resultado", padding=5)
        frame_resultado.pack(fill='x', pady=(0, 5))
        
        self.txt_resultado = tk.Text(
            frame_resultado,
            height=3,
            width=80,
            font=('Consolas', 9),
            wrap='word'
        )
        self.txt_resultado.pack(fill='both', expand=True)
        self.txt_resultado.insert('1.0', "Haga clic en Calcular para ver resultados")
        self.txt_resultado.config(state='disabled')
        
        # GRAFICA
        frame_grafica = ttk.LabelFrame(frame_der, text="Visualizacion", padding=5)
        frame_grafica.pack(fill='both', expand=True)
        
        self.fig = Figure(figsize=(8, 4), dpi=100)
        self.ax = self.fig.add_subplot(111)
        
        self.canvas = FigureCanvasTkAgg(self.fig, master=frame_grafica)
        self.canvas.get_tk_widget().pack(fill='both', expand=True)
    
    def calcular(self):
        """Calcula Cuadratura Adaptativa."""
        funcion_str = self.txt_funcion.get()
        
        if not funcion_str:
            messagebox.showerror("Error", "Ingrese una funcion")
            return
        
        try:
            a = float(self.txt_a.get())
            b = float(self.txt_b.get())
            tol = float(self.txt_tolerancia.get())
            max_rec = int(self.txt_max_rec.get())
            
            if a >= b:
                messagebox.showerror("Error", "El limite inferior debe ser menor que el superior")
                return
            
            if tol <= 0:
                messagebox.showerror("Error", "La tolerancia debe ser positiva")
                return
            
            # Calcular
            integral, segmentos, subdivisiones = cuadratura_adaptativa(funcion_str, a, b, tolerancia=tol, max_recursion=max_rec)
            
            # Mostrar tabla
            self.mostrar_tabla_segmentos(segmentos)
            
            # Mostrar resultados
            error_total = sum(s.error for s in segmentos)
            
            texto = f"Integral aproximada:  I ~ {integral:.10f}\n\n"
            texto += f"Cota de error total:  |Et| <= {error_total:.10e}\n"
            texto += f"Numero de subdivisiones: {subdivisiones}"
            
            self.txt_resultado.config(state='normal')
            self.txt_resultado.delete('1.0', 'end')
            self.txt_resultado.insert('1.0', texto)
            self.txt_resultado.config(state='disabled')
            
            # Graficar
            self.graficar(funcion_str, a, b, integral, segmentos)
            
            messagebox.showinfo(
                "Cuadratura Adaptativa",
                f"Calculo completado\n\nIntegral ~ {integral:.10f}\nSegmentos: {len(segmentos)}",
                parent=self
            )
            
        except Exception as e:
            messagebox.showerror("Error", str(e), parent=self)
    
    def mostrar_tabla_segmentos(self, segmentos):
        """Muestra tabla de segmentos."""
        # Limpiar tabla
        for item in self.tabla.get_children():
            self.tabla.delete(item)
        
        # Ordenar segmentos por limite inferior
        segmentos_ord = sorted(segmentos, key=lambda s: s.a)
        
        for i, seg in enumerate(segmentos_ord, 1):
            longitud = seg.b - seg.a
            self.tabla.insert('', 'end', text=str(i), values=[
                f"[{seg.a:.4f}, {seg.b:.4f}]",
                f"{longitud:.6f}",
                f"{seg.valor:.8f}",
                f"{seg.error:.2e}",
                str(seg.nivel)
            ])
    
    def graficar_manual(self):
        """Grafica sin calcular."""
        try:
            funcion_str = self.txt_funcion.get()
            a = float(self.txt_a.get())
            b = float(self.txt_b.get())
            tol = float(self.txt_tolerancia.get())
            max_rec = int(self.txt_max_rec.get())
            
            integral, segmentos, _ = cuadratura_adaptativa(funcion_str, a, b, tolerancia=tol, max_recursion=max_rec)
            self.graficar(funcion_str, a, b, integral, segmentos)
        except Exception as e:
            messagebox.showerror("Error", str(e), parent=self)
    
    def graficar(self, funcion_str, a, b, integral, segmentos):
        """Grafica con colores por nivel de recursion."""
        try:
            f = parse_function(funcion_str)
            
            # Rango de graficacion
            rango_extra = abs(b - a) * 0.1
            x_min = a - rango_extra
            x_max = b + rango_extra
            
            x = np.linspace(x_min, x_max, 500)
            y = np.array([f(xi) for xi in x])
            
            self.ax.clear()
            
            # Colores por nivel
            colores_nivel = ['#00ff00', '#ffff00', '#ffa500', '#ff0000', '#8b008b', '#800080']
            
            # Graficar la funcion
            self.ax.plot(x, y, 'k-', linewidth=2.5, label=f'f(x) = {funcion_str}', zorder=5)
            
            # Agrupar segmentos por nivel
            seg_por_nivel = {}
            for seg in segmentos:
                if seg.nivel not in seg_por_nivel:
                    seg_por_nivel[seg.nivel] = []
                seg_por_nivel[seg.nivel].append(seg)
            
            # Graficar areas por nivel
            for nivel, segs in sorted(seg_por_nivel.items()):
                color = colores_nivel[min(nivel, len(colores_nivel)-1)]
                for seg in segs:
                    x_fill = np.linspace(seg.a, seg.b, 50)
                    y_fill = np.array([f(xi) for xi in x_fill])
                    
                    self.ax.fill_between(x_fill, 0, y_fill, alpha=0.4, color=color, edgecolor='none', zorder=2)
            
            # Lineas verticales en limites
            self.ax.axvline(a, color='#dd3333', linestyle='--', linewidth=2, alpha=0.8, zorder=1)
            self.ax.axvline(b, color='#dd3333', linestyle='--', linewidth=2, alpha=0.8, zorder=1)
            
            self.ax.axhline(0, color='#999999', linestyle='-', linewidth=0.8, zorder=0)
            
            # Configurar ejes
            self.ax.set_xlabel('x', fontsize=12, fontweight='bold')
            self.ax.set_ylabel('f(x)', fontsize=12, fontweight='bold')
            self.ax.set_title(f'Cuadratura Adaptativa - Integral ~ {integral:.6f}', fontsize=13, fontweight='bold', pad=15)
            
            # Leyenda de niveles
            handles = []
            for nivel in sorted(seg_por_nivel.keys()):
                color = colores_nivel[min(nivel, len(colores_nivel)-1)]
                cantidad = len(seg_por_nivel[nivel])
                from matplotlib.patches import Patch
                handles.append(Patch(facecolor=color, alpha=0.4, label=f'Nivel {nivel} ({cantidad} seg.)'))
            
            if handles:
                legend = self.ax.legend(handles=handles, loc='upper left', frameon=True, fancybox=False, 
                                       edgecolor='#333333', facecolor='white', framealpha=0.95)
                legend.get_frame().set_linewidth(1)
            
            # Grid
            self.ax.grid(True, alpha=0.25, linestyle='-', linewidth=0.5)
            self.ax.set_axisbelow(True)
            
            # Margenes
            self.ax.margins(0.05)
            
            self.fig.tight_layout()
            self.canvas.draw()
        except Exception as e:
            messagebox.showerror("Error al graficar", str(e))
