"""
Formulario para Polinomio de Newton con Diferencias Finitas (puntos equidistantes).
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

from backend.interpolacion import newton_diferencias_finitas, neville


class FormularioNewtonDiferenciasFinitas(tk.Toplevel):
    """Formulario para Newton con Diferencias Finitas."""
    
    def __init__(self, parent):
        super().__init__(parent)
        
        self.title("Newton - Diferencias Finitas (h constante)")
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
        frame_izq = ttk.LabelFrame(main_container, text="Datos de Entrada", padding=15)
        frame_izq.pack(side='left', fill='y', padx=(0, 10))
        
        ttk.Label(frame_izq, text="Newton Dif. Finitas", font=('Segoe UI', 13, 'bold')).pack(pady=(0, 20))
        
        # Info
        info = ttk.Label(
            frame_izq,
            text="Nota: Los puntos DEBEN ser\nequidistantes (h constante)",
            font=('Segoe UI', 9, 'italic'),
            foreground='#d35400',
            justify='center'
        )
        info.pack(pady=10)
        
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
            height=7,
            yscrollcommand=scrollbar_entrada.set
        )
        scrollbar_entrada.config(command=self.tabla_puntos.yview)
        
        self.tabla_puntos.heading('x', text='x')
        self.tabla_puntos.heading('y', text='y')
        self.tabla_puntos.column('x', width=100, anchor='center')
        self.tabla_puntos.column('y', width=100, anchor='center')
        
        self.tabla_puntos.pack(fill='both', expand=True)
        
        # Datos de ejemplo (equidistantes con h=0.2)
        ejemplos = [(0.0, 1.0), (0.2, 1.2214), (0.4, 1.4918), (0.6, 1.8221), (0.8, 2.2255)]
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
        
        # Valor a interpolar
        ttk.Label(frame_izq, text="Valor a interpolar (x):", font=('Segoe UI', 10)).pack(anchor='w', pady=(15, 5))
        self.txt_interpolar = ttk.Entry(frame_izq, width=25, font=('Consolas', 10))
        self.txt_interpolar.pack(pady=5)
        self.txt_interpolar.insert(0, "0.5")
        
        # Botones
        frame_botones = ttk.Frame(frame_izq)
        frame_botones.pack(pady=25)
        
        ttk.Button(frame_botones, text="▶ Calcular", command=self.calcular, width=18).grid(row=0, column=0, pady=5)
        ttk.Button(frame_botones, text="Exportar Excel", command=self.exportar, width=18).grid(row=1, column=0, pady=5)
        ttk.Button(frame_botones, text="✕ Cerrar", command=self.destroy, width=18).grid(row=2, column=0, pady=5)
        
        # RESULTADOS
        frame_der = ttk.Frame(main_container)
        frame_der.pack(side='right', fill='both', expand=True)
        
        # Resultado
        frame_resultado = ttk.LabelFrame(frame_der, text="Resultado", padding=10)
        frame_resultado.pack(fill='x', pady=(0, 10))
        
        self.txt_resultado = tk.Text(
            frame_resultado,
            height=4,
            width=70,
            font=('Consolas', 10),
            wrap='word'
        )
        self.txt_resultado.pack(fill='both', expand=True)
        self.txt_resultado.insert('1.0', "Ejecute el cálculo para ver resultados")
        self.txt_resultado.config(state='disabled')
        
        # Tabla de diferencias finitas
        frame_tabla = ttk.LabelFrame(frame_der, text="Tabla de Diferencias Finitas (Δʲy)", padding=10)
        frame_tabla.pack(fill='both', expand=False, pady=(0, 10))
        
        scrollbar_tabla = ttk.Scrollbar(frame_tabla)
        scrollbar_tabla.pack(side='right', fill='y')
        
        mono_font = font.Font(family='Consolas', size=9)
        
        self.txt_tabla = tk.Text(
            frame_tabla,
            height=10,
            width=85,
            font=mono_font,
            yscrollcommand=scrollbar_tabla.set,
            wrap='none'
        )
        scrollbar_tabla.config(command=self.txt_tabla.yview)
        self.txt_tabla.pack(fill='both', expand=True)
        self.txt_tabla.insert('1.0', "La tabla se mostrará aquí...")
        self.txt_tabla.config(state='disabled')
        
        # Gráfica
        frame_grafica = ttk.LabelFrame(frame_der, text="Visualización", padding=10)
        frame_grafica.pack(fill='both', expand=True)
        
        self.figura = Figure(figsize=(8, 4), dpi=100)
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
        """Calcula usando Newton con diferencias finitas."""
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
            
            x_interpolar = float(self.txt_interpolar.get())
            
            # Calcular
            resultado, tabla_dif, polinomio_str, h = newton_diferencias_finitas(x_data, y_data, x_interpolar)
            
            s = (x_interpolar - x_data[0]) / h
            
            # Mostrar resultado
            texto_resultado = f"P({x_interpolar}) ≈ {resultado:.10f}\n\n"
            texto_resultado += f"h (espaciado) = {h:.6f}\n"
            texto_resultado += f"s = (x - x₀)/h = {s:.6f}"
            
            self.txt_resultado.config(state='normal')
            self.txt_resultado.delete('1.0', 'end')
            self.txt_resultado.insert('1.0', texto_resultado)
            self.txt_resultado.config(state='disabled')
            
            # Mostrar tabla
            self.mostrar_tabla(tabla_dif)
            
            # Graficar
            self.graficar(x_data, y_data, x_interpolar, resultado)
            
        except ValueError as ve:
            messagebox.showerror("Error", str(ve), parent=self)
        except Exception as e:
            messagebox.showerror("Error", str(e), parent=self)

    def exportar(self):
        """Exporta los resultados a Excel con información completa."""
        try:
            # Obtener puntos
            items = self.tabla_puntos.get_children()
            if len(items) < 2:
                messagebox.showwarning("Advertencia", "No hay datos para exportar")
                return
            
            x_data = []
            y_data = []
            
            for item in items:
                valores = self.tabla_puntos.item(item)['values']
                x_data.append(float(valores[0]))
                y_data.append(float(valores[1]))
            
            x_data = np.array(x_data)
            y_data = np.array(y_data)
            
            x_interpolar = float(self.txt_interpolar.get())
            
            from backend.interpolacion import newton_diferencias_finitas
            from backend.export_utils import exportar_excel_completo
            
            resultado, tabla_dif, polinomio_str, h = newton_diferencias_finitas(x_data, y_data, x_interpolar)
            
            # Construir datos de tabla de diferencias
            n = len(tabla_dif)
            headers = ["i", "xi", "yi"]
            for j in range(1, n):
                headers.append(f"Δ^{j}y")
                
            data = []
            for i in range(n):
                row = [i, f"{x_data[i]:.6f}", f"{tabla_dif[i][0]:.8f}"]
                for j in range(1, n):
                    if j <= n - i - 1:
                        row.append(f"{tabla_dif[i][j]:.8f}")
                    else:
                        row.append("")
                data.append(row)
                
            # Metadata
            metadata = {
                'titulo_metodo': 'MÉTODO DE NEWTON CON DIFERENCIAS FINITAS',
                'parametros': {
                    'Puntos de entrada': f"{len(x_data)} puntos equidistantes",
                    'Espaciado (h)': f"{h:.6f}",
                    'Punto a interpolar': f"{x_interpolar}"
                },
                'resultados': {
                    'Polinomio interpolante': polinomio_str,
                    f'P({x_interpolar})': f"{resultado:.10f}"
                }
            }
            
            if exportar_excel_completo(data, headers, metadata=metadata, figura=self.figura, sheet_name="Newton Diferencias Finitas"):
                messagebox.showinfo("Éxito", "Datos exportados correctamente")
                
        except Exception as e:
            messagebox.showerror("Error", f"Error al exportar: {str(e)}")

    
    def mostrar_tabla(self, tabla):
        """Muestra la tabla de diferencias finitas."""
        n = len(tabla)
        
        # Encabezados
        texto = " " * 8
        for j in range(n):
            if j == 0:
                texto += "y".center(14)
            else:
                texto += f"Δ^{j}y".center(14)
        texto += "\n"
        texto += "=" * (8 + 14 * n) + "\n"
        
        # Filas
        for i in range(n):
            texto += f"i={i}".ljust(8)
            for j in range(n):
                if j <= n - i - 1:
                    valor = tabla[i][j]
                    texto += f"{valor:14.8f}"
                else:
                    texto += " " * 14
            texto += "\n"
        
        self.txt_tabla.config(state='normal')
        self.txt_tabla.delete('1.0', 'end')
        self.txt_tabla.insert('1.0', texto)
        self.txt_tabla.config(state='disabled')
    
    def graficar(self, x_data, y_data, x_inter, y_inter):
        """Grafica."""
        try:
            self.ax.clear()
            
            x_min = min(x_data.min(), x_inter) - 0.3
            x_max = max(x_data.max(), x_inter) + 0.3
            x_plot = np.linspace(x_min, x_max, 200)
            
            # Interpolar en muchos puntos
            y_plot = []
            for x in x_plot:
                try:
                    y, _ = neville(x_data, y_data, x)
                    y_plot.append(y)
                except:
                    y_plot.append(np.nan)
            
            self.ax.plot(x_plot, y_plot, 'b-', linewidth=2, label='Polinomio')
            self.ax.plot(x_data, y_data, 'ro', markersize=8, label='Puntos (h constante)')
            self.ax.plot(x_inter, y_inter, 'gd', markersize=12, label=f'Interpolado')
            
            self.ax.set_xlabel('x')
            self.ax.set_ylabel('y')
            self.ax.set_title('Newton - Diferencias Finitas', fontweight='bold')
            self.ax.legend()
            self.ax.grid(True, alpha=0.3)
            
            self.canvas.draw()
        except:
            pass
