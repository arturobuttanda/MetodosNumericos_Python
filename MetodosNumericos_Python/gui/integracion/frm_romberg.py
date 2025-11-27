"""
Formulario para Integración de Romberg.
"""

import tkinter as tk
from tkinter import ttk, messagebox, font
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

import matplotlib
matplotlib.use('TkAgg')
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import numpy as np

from backend.integracion import romberg
from backend.utils import parse_function, validar_entradas, get_sympy_expression


class FormularioRomberg(tk.Toplevel):
    """Formulario para Integración de Romberg."""
    
    def __init__(self, parent):
        super().__init__(parent)
        
        self.title("Integración de Romberg")
        self.geometry("1450x850")
        self.configure(bg='#f5f5f5')
        
        self.transient(parent)
        self.grab_set()
        
        self.crear_widgets()
        
    def crear_widgets(self):
        """Crea widgets."""
        main_container = ttk.Frame(self)
        main_container.pack(fill='both', expand=True, padx=10, pady=10)
        
        # INPUTS
        frame_izq = ttk.LabelFrame(main_container, text="Parámetros", padding=15)
        frame_izq.pack(side='left', fill='y', padx=(0, 10))
        
        ttk.Label(frame_izq, text="Método de Romberg", font=('Segoe UI', 20, 'bold')).pack(pady=(0, 20))
        
        ttk.Label(frame_izq, text="Función f(x):", font=('Segoe UI', 10)).pack(anchor='w', pady=(10, 5))
        self.txt_funcion = ttk.Entry(frame_izq, width=40, font=('Consolas', 10))
        self.txt_funcion.pack(pady=5)
        self.txt_funcion.insert(0, "np.sin(x)")
        
        ttk.Label(frame_izq, text="Límite inferior (a):", font=('Segoe UI', 10)).pack(anchor='w', pady=(10, 5))
        self.txt_a = ttk.Entry(frame_izq, width=25, font=('Consolas', 10))
        self.txt_a.pack(pady=5)
        self.txt_a.insert(0, "0")
        
        ttk.Label(frame_izq, text="Límite superior (b):", font=('Segoe UI', 10)).pack(anchor='w', pady=(10, 5))
        self.txt_b = ttk.Entry(frame_izq, width=25, font=('Consolas', 10))
        self.txt_b.pack(pady=5)
        self.txt_b.insert(0, "3.14159265359")
        
        ttk.Label(frame_izq, text="Niveles máximos:", font=('Segoe UI', 10)).pack(anchor='w', pady=(10, 5))
        self.txt_iter = ttk.Entry(frame_izq, width=25, font=('Consolas', 10))
        self.txt_iter.pack(pady=5)
        self.txt_iter.insert(0, "8")
        
        ttk.Label(frame_izq, text="Tolerancia:", font=('Segoe UI', 10)).pack(anchor='w', pady=(10, 5))
        self.txt_error = ttk.Entry(frame_izq, width=25, font=('Consolas', 10))
        self.txt_error.pack(pady=5)
        self.txt_error.insert(0, "1e-6")
        
        # Información
        info_label = ttk.Label(
            frame_izq,
            text="Extrapolación de Richardson\nsobre el trapecio para\nalta precisión",
            font=('Segoe UI', 9, 'italic'),
            foreground='#555',
            justify='center'
        )
        info_label.pack(pady=15)
        
        # Botones
        frame_botones = ttk.Frame(frame_izq)
        frame_botones.pack(pady=20)
        
        ttk.Button(frame_botones, text="▶ Calcular", command=self.calcular, width=18).grid(row=0, column=0, pady=5)
        ttk.Button(frame_botones, text="📊 Graficar", command=self.graficar_manual, width=18).grid(row=1, column=0, pady=5)
        ttk.Button(frame_botones, text="Exportar Excel", command=self.exportar, width=18).grid(row=2, column=0, pady=5)
        ttk.Button(frame_botones, text="✕ Cerrar", command=self.destroy, width=18).grid(row=3, column=0, pady=5)
        
        # RESULTADOS
        frame_der = ttk.Frame(main_container)
        frame_der.pack(side='right', fill='both', expand=True)
        
        # Resultado text (arriba)
        frame_resultado = ttk.LabelFrame(frame_der, text="Resultado Final", padding=10)
        frame_resultado.pack(fill='x', pady=(0, 10))
        
        self.txt_resultado = tk.Text(
            frame_resultado,
            height=5,
            width=70,
            font=('Consolas', 10),
            wrap='word'
        )
        self.txt_resultado.pack(fill='both', expand=True)
        self.txt_resultado.insert('1.0', "Ejecute el cálculo para ver resultados")
        self.txt_resultado.config(state='disabled')
        
        # Tabla Triangular de Romberg usando Treeview
        frame_tabla = ttk.LabelFrame(frame_der, text="Tabla de Romberg", padding=10)
        frame_tabla.pack(fill='both', expand=False, pady=(0, 10))
        
        # Estilo personalizado para Treeview
        estilo = ttk.Style()
        estilo.configure("Romberg.Treeview", rowheight=24, font=('Consolas', 9), relief='solid', borderwidth=1)
        estilo.configure("Romberg.Treeview.Heading", font=('Consolas', 10, 'bold'), background='#e0e0e0', foreground='#000000', relief='raised', borderwidth=1)
        estilo.map("Romberg.Treeview",
                   background=[('selected', '#0078d4')],
                   foreground=[('selected', 'white')])
        estilo.map("Romberg.Treeview.Heading",
                   background=[('active', '#d0d0d0')])
        
        # Frame con scrollbars para el Treeview
        frame_tree = ttk.Frame(frame_tabla)
        frame_tree.pack(fill='both', expand=True)
        
        scrollbar_h = ttk.Scrollbar(frame_tree, orient='horizontal')
        scrollbar_h.pack(side='bottom', fill='x')
        
        scrollbar_v = ttk.Scrollbar(frame_tree, orient='vertical')
        scrollbar_v.pack(side='right', fill='y')
        
        self.tree_tabla = ttk.Treeview(
            frame_tree,
            columns=[],
            height=10,
            style="Romberg.Treeview",
            xscrollcommand=scrollbar_h.set,
            yscrollcommand=scrollbar_v.set
        )
        scrollbar_h.config(command=self.tree_tabla.xview)
        scrollbar_v.config(command=self.tree_tabla.yview)
        self.tree_tabla.pack(fill='both', expand=True)
        
        # Placeholder inicial
        self.tree_tabla.insert('', 'end', text='La tabla se mostrará aquí...')
        
        # Gráfica
        frame_grafica = ttk.LabelFrame(frame_der, text="Visualización", padding=10)
        frame_grafica.pack(fill='both', expand=True)
        
        self.figura = Figure(figsize=(8, 4), dpi=100)
        self.ax = self.figura.add_subplot(111)
        self.ax.grid(True, alpha=0.3)
        
        self.canvas = FigureCanvasTkAgg(self.figura, master=frame_grafica)
        self.canvas.get_tk_widget().pack(fill='both', expand=True)
        
    def calcular(self):
        """Calcula Romberg."""
        funcion_str = self.txt_funcion.get()
        valido, mensaje = validar_entradas(
            self.txt_a.get(),
            self.txt_b.get(),
            self.txt_iter.get(),
            self.txt_error.get()
        )
        
        if not valido:
            messagebox.showerror("Error", mensaje)
            return
        
        try:
            a = float(self.txt_a.get())
            b = float(self.txt_b.get())
            max_iter = int(self.txt_iter.get())
            error_max = float(self.txt_error.get())
            
            if a >= b:
                messagebox.showerror("Error", "El límite inferior debe ser menor que el superior")
                return
            
            if max_iter < 1 or max_iter > 15:
                messagebox.showerror("Error", "Los niveles deben estar entre 1 y 15")
                return
            
            # Calcular con Romberg
            resultado, iteraciones, tabla = romberg(funcion_str, a, b, max_iter, error_max)
            
            niveles = tabla.shape[0]
            
            # Mostrar resultado final
            texto_resultado = f"Integral:  I ≈ {resultado:.12f}\n\n"
            texto_resultado += f"Función: f(x) = {funcion_str}\n"
            texto_resultado += f"Intervalo: [{a}, {b}]\n"
            texto_resultado += f"Niveles usados: {niveles}\n"
            
            self.txt_resultado.config(state='normal')
            self.txt_resultado.delete('1.0', 'end')
            self.txt_resultado.insert('1.0', texto_resultado)
            self.txt_resultado.config(state='disabled')
            
            # Mostrar tabla triangular
            self.mostrar_tabla_triangular(tabla)
            
            # Graficar
            self.graficar(funcion_str, a, b, resultado)
            
            # Guardar resultado para exportación
            self.resultado_final = resultado
            
            messagebox.showinfo(
                "Romberg",
                f"✓ Cálculo completado\n\nIntegral ≈ {resultado:.10f}\nNiveles: {niveles}",
                parent=self
            )
            
        except Exception as e:
            messagebox.showerror("Error", str(e), parent=self)

    def exportar(self):
        """Exporta los resultados a Excel con información completa."""
        try:
            if not hasattr(self, 'tree_tabla') or not self.tree_tabla.get_children():
                messagebox.showwarning("Advertencia", "No hay datos para exportar")
                return
                
            from backend.export_utils import exportar_excel_completo, extraer_datos_treeview, obtener_headers_treeview
            
            data = extraer_datos_treeview(self.tree_tabla)
            headers = obtener_headers_treeview(self.tree_tabla)
            
            metadata = {
                'titulo_metodo': 'INTEGRACIÓN POR ROMBERG',
                'parametros': {
                    'Función': self.txt_funcion.get(),
                    'Límite inferior (a)': self.txt_a.get(),
                    'Límite superior (b)': self.txt_b.get(),
                    'Niveles': self.txt_iter.get(),
                    'Error máximo': self.txt_error.get()
                },
                'resultados': {
                    'Integral aproximada': f"{self.resultado_final:.14f}" if hasattr(self, 'resultado_final') else "N/A",
                    'Niveles usados': len(data) if data else 0
                }
            }
            
            if exportar_excel_completo(data, headers, metadata=metadata, figura=self.figura):
                messagebox.showinfo("Éxito", "Datos exportados correctamente")
                
        except Exception as e:
            messagebox.showerror("Error", f"Error al exportar: {str(e)}")

    
    def mostrar_tabla_triangular(self, tabla):
        """Muestra la tabla de Romberg en formato triangular usando Treeview."""
        n = tabla.shape[0]
        
        # Limpiar Treeview
        for item in self.tree_tabla.get_children():
            self.tree_tabla.delete(item)
        
        # Reconfigurar columnas: una para "Nivel" y luego n columnas para R_1, R_2, ..., R_n
        self.tree_tabla['columns'] = [f'R_{j+1}' for j in range(n)]
        
        # Configurar columna #0 (índice)
        self.tree_tabla.column('#0', width=60, anchor='center')
        self.tree_tabla.heading('#0', text='Nivel')
        
        # Configurar columnas para cada R_j
        for j in range(n):
            col_name = f'R_{j+1}'
            self.tree_tabla.column(col_name, width=110, anchor='center')
            self.tree_tabla.heading(col_name, text=col_name)
        
        # Insertar datos: para cada fila i, mostrar columnas 0 a i
        for i in range(n):
            valores = []
            for j in range(n):
                if j <= i:
                    valores.append(f'{tabla[i, j]:.10f}')
                else:
                    valores.append('')
            
            self.tree_tabla.insert('', 'end', text=f'N{i+1}', values=valores)
    
    def graficar_manual(self):
        """Grafica sin calcular (botón graficar)."""
        try:
            funcion_str = self.txt_funcion.get()
            a = float(self.txt_a.get())
            b = float(self.txt_b.get())
            max_iter = int(self.txt_iter.get())
            error_max = float(self.txt_error.get())
            resultado, _, _ = romberg(funcion_str, a, b, max_iter, error_max)
            self.graficar(funcion_str, a, b, resultado)
        except Exception as e:
            messagebox.showerror("Error", str(e), parent=self)
    
    def graficar(self, funcion_str, a, b, integral):
        """Grafica la función con el área de integración, estilo similar a C#."""
        try:
            f = parse_function(funcion_str)
            
            # Rango de graficación
            rango_extra = abs(b - a) * 0.1
            x_min = a - rango_extra
            x_max = b + rango_extra
            
            x = np.linspace(x_min, x_max, 500)
            y = np.array([f(xi) for xi in x])
            
            self.ax.clear()
            
            # Graficar función con línea negra gruesa
            self.ax.plot(x, y, 'k-', linewidth=2.5, label='f(x) = ' + funcion_str, zorder=3)
            
            # Área bajo la curva con relleno azul claro
            x_fill = np.linspace(a, b, 200)
            y_fill = np.array([f(xi) for xi in x_fill])
            self.ax.fill_between(x_fill, 0, y_fill, alpha=0.35, color='#5588dd', edgecolor='none', zorder=2)
            
            # Líneas verticales en límites (rojo punteado)
            self.ax.axvline(a, color='#dd3333', linestyle='--', linewidth=2, alpha=0.8, zorder=1)
            self.ax.axvline(b, color='#dd3333', linestyle='--', linewidth=2, alpha=0.8, zorder=1)
            
            # Línea horizontal en y=0 (gris claro)
            self.ax.axhline(0, color='#999999', linestyle='-', linewidth=0.8, zorder=0)
            
            # Configurar ejes
            self.ax.set_xlabel('x', fontsize=12, fontweight='bold')
            self.ax.set_ylabel('f(x)', fontsize=12, fontweight='bold')
            self.ax.set_title(f'Integración de Romberg\nI ≈ {integral:.6f}', fontsize=13, fontweight='bold', pad=15)
            
            # Leyenda con fondo blanco y borde
            legend = self.ax.legend(loc='upper left', frameon=True, fancybox=False, shadow=False, 
                                   edgecolor='#333333', facecolor='white', framealpha=0.95)
            legend.get_frame().set_linewidth(1)
            
            # Grid más suave
            self.ax.grid(True, alpha=0.25, linestyle='-', linewidth=0.5)
            self.ax.set_axisbelow(True)
            
            # Ajustar límites y márgenes
            self.ax.margins(0.05)
            
            self.figura.tight_layout()
            self.canvas.draw()
        except Exception as e:
            pass
