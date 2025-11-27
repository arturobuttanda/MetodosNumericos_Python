"""
Formulario para Cuadratura Gaussiana.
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

from backend.integracion import cuadratura_gaussiana, calcular_cota_error_gaussiana
from backend.utils import parse_function, validar_entradas, get_sympy_expression


class FormularioCuadraturaGaussiana(tk.Toplevel):
    """Formulario para Cuadratura Gaussiana."""
    
    def __init__(self, parent):
        super().__init__(parent)
        
        self.title("Cuadratura Gaussiana")
        self.geometry("1400x900")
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
        
        ttk.Label(frame_izq, text="Cuadratura Gaussiana", font=('Segoe UI', 16, 'bold')).pack(pady=(0, 20))
        
        ttk.Label(frame_izq, text="Función f(x):", font=('Segoe UI', 10)).pack(anchor='w', pady=(10, 5))
        self.txt_funcion = ttk.Entry(frame_izq, width=40, font=('Consolas', 10))
        self.txt_funcion.pack(pady=5)
        self.txt_funcion.insert(0, "cos(x)")
        
        ttk.Label(frame_izq, text="Límite inferior (a):", font=('Segoe UI', 10)).pack(anchor='w', pady=(10, 5))
        self.txt_a = ttk.Entry(frame_izq, width=25, font=('Consolas', 10))
        self.txt_a.pack(pady=5)
        self.txt_a.insert(0, "0")
        
        ttk.Label(frame_izq, text="Límite superior (b):", font=('Segoe UI', 10)).pack(anchor='w', pady=(10, 5))
        self.txt_b = ttk.Entry(frame_izq, width=25, font=('Consolas', 10))
        self.txt_b.pack(pady=5)
        self.txt_b.insert(0, "2")
        
        ttk.Label(frame_izq, text="Puntos (Grado Legendre):", font=('Segoe UI', 10)).pack(anchor='w', pady=(10, 5))
        self.combo_puntos = ttk.Combobox(frame_izq, values=[2, 3, 4, 5, 6], state='readonly', width=22, font=('Consolas', 10))
        self.combo_puntos.pack(pady=5)
        self.combo_puntos.set(3)
        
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
            height=12,
            width=85,
            font=('Consolas', 9),
            wrap='word'
        )
        self.txt_resultado.pack(fill='both', expand=True)
        self.txt_resultado.insert('1.0', "Ejecute el cálculo para ver resultados")
        self.txt_resultado.config(state='disabled')
        
        # Gráfica
        frame_grafica = ttk.LabelFrame(frame_der, text="Visualización", padding=10)
        frame_grafica.pack(fill='both', expand=True)
        
        self.figura = Figure(figsize=(8, 4), dpi=100)
        self.ax = self.figura.add_subplot(111)
        self.ax.grid(True, alpha=0.3)
        
        self.canvas = FigureCanvasTkAgg(self.figura, master=frame_grafica)
        self.canvas.get_tk_widget().pack(fill='both', expand=True)
        
    def calcular(self):
        """Calcula Cuadratura Gaussiana."""
        funcion_str = self.txt_funcion.get()
        valido, mensaje = validar_entradas(
            self.txt_a.get(),
            self.txt_b.get()
        )
        
        if not valido:
            messagebox.showerror("Error", mensaje)
            return
        
        try:
            a = float(self.txt_a.get())
            b = float(self.txt_b.get())
            n = int(self.combo_puntos.get())
            
            if a >= b:
                messagebox.showerror("Error", "El límite inferior debe ser menor que el superior")
                return
            
            # Calcular Cuadratura Gaussiana
            resultado, detalles = cuadratura_gaussiana(funcion_str, a, b, n)
            
            # Calcular cota de error
            cota_error = calcular_cota_error_gaussiana(funcion_str, a, b, n)
            
            # Mostrar resultados
            self.mostrar_resultados(resultado, detalles, funcion_str, a, b, n, cota_error)
            
            # Graficar
            self.graficar(funcion_str, a, b, resultado, detalles)
            
            messagebox.showinfo(
                "Cuadratura Gaussiana",
                f"✓ Cálculo completado\n\nIntegral ≈ {resultado:.12f}",
                parent=self
            )
            
            # Guardar resultado para exportación
            self.resultado_integral = resultado
            
        except Exception as e:
            messagebox.showerror("Error", str(e), parent=self)

    def exportar(self):
        """Exporta los resultados a Excel con información completa."""
        try:
            # Verificar que hay datos calculados
            if not hasattr(self, 'resultado_integral'):
                messagebox.showwarning("Advertencia", "No hay datos para exportar. Calcule primero.")
                return
            
            from backend.export_utils import exportar_excel_completo
            from backend.integracion import cuadratura_gaussiana
            
            # Recalcular para obtener los datos completos
            funcion_str = self.txt_funcion.get()
            a = float(self.txt_a.get())
            b = float(self.txt_b.get())
            n = int(self.combo_puntos.get())
            
            resultado, detalles = cuadratura_gaussiana(funcion_str, a, b, n)
            
            # Construir tabla de datos
            data = []
            headers = ['i', 'xi (Normalizado)', 'xi (Transformado)', 'Peso wi', 'f(xi)', 'wi * f(xi)']
            
            for i in range(n):
                x_norm = detalles['nodos'][i]
                x_trans = detalles['factor_escala'] * x_norm + detalles['factor_desplazamiento']
                peso = detalles['pesos'][i]
                val_func = detalles['valores_funcion'][i]
                producto = peso * val_func
                
                data.append([
                    i + 1,
                    f"{x_norm:.10f}",
                    f"{x_trans:.10f}",
                    f"{peso:.10f}",
                    f"{val_func:.10f}",
                    f"{producto:.10f}"
                ])
            
            # Calcular integral exacta si es posible
            integral_exacta = None
            error_real = None
            try:
                import sympy as sp
                from backend.utils import get_sympy_expression
                x = sp.Symbol('x')
                expr = get_sympy_expression(funcion_str)
                integral_sym = sp.integrate(expr, (x, a, b))
                integral_exacta = float(integral_sym)
                error_real = abs(integral_exacta - resultado)
            except:
                pass
            
            # Metadata con parámetros y resultados
            metadata = {
                'titulo_metodo': 'CUADRATURA GAUSSIANA',
                'parametros': {
                    'Función': funcion_str,
                    'Límite inferior (a)': f"{a}",
                    'Límite superior (b)': f"{b}",
                    'Orden (n puntos)': f"{n}"
                },
                'resultados': {
                    'Integral aproximada': f"{resultado:.14f}",
                    'Integral exacta': f"{integral_exacta:.14f}" if integral_exacta is not None else "N/A",
                    'Error absoluto': f"{error_real:.6e}" if error_real is not None else "N/A"
                }
            }
            
            if exportar_excel_completo(data, headers, metadata=metadata, figura=self.figura, sheet_name="Cuadratura Gaussiana"):
                messagebox.showinfo("Éxito", "Datos exportados correctamente")
                
        except Exception as e:
            messagebox.showerror("Error", f"Error al exportar: {str(e)}")

    def mostrar_resultados(self, resultado, detalles, funcion_str, a, b, n, cota_error):
        """Muestra resultados detallados."""
        texto = "ESTRUCTURA DE LA FÓRMULA:\n\n"
        
        # Fórmula con nodos transformados
        texto += "I = "
        for i in range(n):
            x_transformado = detalles['factor_escala'] * detalles['nodos'][i] + detalles['factor_desplazamiento']
            if i > 0:
                texto += " + "
            texto += f"{detalles['pesos'][i]:.6f} × f({x_transformado:.4f})"
        
        texto += "\n\n"
        texto += "I = "
        for i in range(n):
            if i > 0:
                texto += " + "
            texto += f"{detalles['pesos'][i]:.6f} × {detalles['valores_funcion'][i]:.6f}"
        
        texto += "\n\n"
        texto += "═" * 60 + "\n"
        texto += f"  RESULTADO: I ≈ {resultado:.12f}\n"
        texto += "═" * 60 + "\n\n"
        
        # Análisis de error
        if cota_error is not None:
            texto += "ANÁLISIS DE ERROR:\n"
            texto += f"  Orden de derivada: {2*n+2}\n"
            texto += f"  Cota de Error:     |E| ≤ {cota_error:.10e}\n\n"
            texto += f"Fórmula del error (22.26):\n"
            texto += f"  E = [2^(2n+3) × [(n+1)!]^4] / [(2n+3) × [(2n+2)!]^3] × f^(2n+2)(ξ)\n"
            texto += f"  donde n = {n} puntos\n"
        
        # Calcular integral exacta si es posible
        try:
            import sympy as sp
            x = sp.Symbol('x')
            expr = get_sympy_expression(funcion_str)
            integral_sym = sp.integrate(expr, (x, a, b))
            integral_exacta = float(integral_sym)
            error_real = abs(integral_exacta - resultado)
            
            texto += "\n"
            texto += "COMPARACIÓN CON VALOR EXACTO:\n"
            texto += f"  I (Exacta)  = {integral_exacta:.12f}\n"
            texto += f"  Error Real  = {error_real:.10e}\n"
            
            if cota_error is not None and error_real <= cota_error:
                texto += "\n  ✓ El error real está dentro de la cota teórica"
        except:
            pass
        
        self.txt_resultado.config(state='normal')
        self.txt_resultado.delete('1.0', 'end')
        self.txt_resultado.insert('1.0', texto)
        self.txt_resultado.config(state='disabled')
    
    def graficar_manual(self):
        """Grafica sin calcular."""
        try:
            funcion_str = self.txt_funcion.get()
            a = float(self.txt_a.get())
            b = float(self.txt_b.get())
            n = int(self.combo_puntos.get())
            resultado, detalles = cuadratura_gaussiana(funcion_str, a, b, n)
            self.graficar(funcion_str, a, b, resultado, detalles)
        except Exception as e:
            messagebox.showerror("Error", str(e), parent=self)
    
    def graficar(self, funcion_str, a, b, integral, detalles):
        """Grafica la función con puntos de Gauss."""
        try:
            f = parse_function(funcion_str)
            
            # Rango de graficación
            rango_extra = abs(b - a) * 0.1
            x_min = a - rango_extra
            x_max = b + rango_extra
            
            x = np.linspace(x_min, x_max, 500)
            y = np.array([f(xi) for xi in x])
            
            self.ax.clear()
            
            # Graficar función con línea negra
            self.ax.plot(x, y, 'k-', linewidth=2.5, label=f'f(x) = {funcion_str}', zorder=3)
            
            # Área bajo la curva
            x_fill = np.linspace(a, b, 200)
            y_fill = np.array([f(xi) for xi in x_fill])
            self.ax.fill_between(x_fill, 0, y_fill, alpha=0.35, color='#5588dd', edgecolor='none', zorder=2)
            
            # Marcar puntos de Gauss
            n = detalles['num_puntos']
            x_gauss = []
            y_gauss = []
            for i in range(n):
                x_g = detalles['factor_escala'] * detalles['nodos'][i] + detalles['factor_desplazamiento']
                y_g = detalles['valores_funcion'][i]
                x_gauss.append(x_g)
                y_gauss.append(y_g)
            
            self.ax.scatter(x_gauss, y_gauss, color='red', s=100, zorder=4, label=f'Puntos de Gauss (n={n})', marker='o', edgecolors='darkred', linewidths=2)
            
            # Líneas verticales en límites
            self.ax.axvline(a, color='#dd3333', linestyle='--', linewidth=2, alpha=0.8, zorder=1)
            self.ax.axvline(b, color='#dd3333', linestyle='--', linewidth=2, alpha=0.8, zorder=1)
            
            # Línea horizontal en y=0
            self.ax.axhline(0, color='#999999', linestyle='-', linewidth=0.8, zorder=0)
            
            # Configurar ejes
            self.ax.set_xlabel('x', fontsize=12, fontweight='bold')
            self.ax.set_ylabel('f(x)', fontsize=12, fontweight='bold')
            self.ax.set_title(f'Cuadratura Gaussiana (3 puntos)\nI ≈ {integral:.6f}', fontsize=13, fontweight='bold', pad=15)
            
            # Leyenda
            legend = self.ax.legend(loc='upper left', frameon=True, fancybox=False, shadow=False, 
                                   edgecolor='#333333', facecolor='white', framealpha=0.95)
            legend.get_frame().set_linewidth(1)
            
            # Grid
            self.ax.grid(True, alpha=0.25, linestyle='-', linewidth=0.5)
            self.ax.set_axisbelow(True)
            
            # Márgenes
            self.ax.margins(0.05)
            
            self.figura.tight_layout()
            self.canvas.draw()
        except Exception as e:
            pass
