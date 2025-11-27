"""
Ventana principal del programa - Menú índice.

Equivalente a Indice.cs del programa original en C#.
Provee navegación a todos los métodos numéricos.
"""

import tkinter as tk
from tkinter import ttk


class VentanaPrincipal(tk.Tk):
    """Ventana principal del programa de Métodos Numéricos."""
    
    def __init__(self):
        super().__init__()
        
        self.title("Métodos Numéricos - Python Edition")
        self.geometry("900x600")
        self.configure(bg='#f5f5f5')
        
        # Centrar ventana
        self.center_window()
        
        # Configurar estilos
        self.configurar_estilos()
        
        # Crear widgets
        self.crear_widgets()
        
    def center_window(self):
        """Centra la ventana en la pantalla."""
        self.update_idletasks()
        width = self.winfo_width()
        height = self.winfo_height()
        x = (self.winfo_screenwidth() // 2) - (width // 2)
        y = (self.winfo_screenheight() // 2) - (height // 2)
        self.geometry(f'{width}x{height}+{x}+{y}')
        
    def configurar_estilos(self):
        """Configura estilos de ttk."""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Estilo para título
        style.configure(
            'Titulo.TLabel',
            font=('Segoe UI', 28, 'bold'),
            foreground='#2c3e50',
            background='#f5f5f5'
        )
        
        # Estilo para subtítulo
        style.configure(
            'Subtitulo.TLabel',
            font=('Segoe UI', 12),
            foreground='#7f8c8d',
            background='#f5f5f5'
        )
        
        # Estilo para botones de menú
        style.configure(
            'Menu.TButton',
            font=('Segoe UI', 13),
            padding=15,
            background='#3498db',
            foreground='white'
        )
        style.map('Menu.TButton',
                 background=[('active', '#2980b9')])
        
    def crear_widgets(self):
        """Crea los widgets de la interfaz."""
        # Frame principal
        main_frame = ttk.Frame(self, style='TFrame')
        main_frame.pack(fill='both', expand=True)
        
        # Título
        titulo = ttk.Label(
            main_frame,
            text="⚡ Métodos Numéricos",
            style='Titulo.TLabel'
        )
        titulo.pack(pady=(40, 10))
        
        # Subtítulo
        subtitulo = ttk.Label(
            main_frame,
            text="Implementación en Python con interfaz gráfica Tkinter",
            style='Subtitulo.TLabel'
        )
        subtitulo.pack(pady=(0, 40))
        
        # Frame para botones
        botones_frame = ttk.Frame(main_frame)
        botones_frame.pack(pady=20, padx=100, fill='both', expand=True)
        
        # Botón Ecuaciones de 1 Variable
        btn_ecuaciones = ttk.Button(
            botones_frame,
            text="📐 Ecuaciones de 1 Variable",
            style='Menu.TButton',
            command=self.abrir_menu_ecuaciones
        )
        btn_ecuaciones.pack(fill='x', pady=15, ipady=10)
        
        # Botón Derivación e Integración
        btn_deriv_integ = ttk.Button(
            botones_frame,
            text="∫ Derivación e Integración",
            style='Menu.TButton',
            command=self.abrir_menu_deriv_integ
        )
        btn_deriv_integ.pack(fill='x', pady=15, ipady=10)
        
        # Footer
        footer = ttk.Label(
            main_frame,
            text="Conversión de C# Windows Forms a Python | v1.0.0",
            style='Subtitulo.TLabel'
        )
        footer.pack(side='bottom', pady=20)
        
    def abrir_menu_ecuaciones(self):
        """Abre menú desplegable de ecuaciones."""
        menu = tk.Menu(self, tearoff=0, font=('Segoe UI', 11))
        menu.add_command(label="Bisección", command=self.abrir_biseccion)
        menu.add_command(label="Newton-Raphson", command=self.abrir_newton)
        menu.add_command(label="Secante", command=self.abrir_secante)
        menu.add_command(label="Punto Fijo", command=self.abrir_punto_fijo)
        menu.add_command(label="Falsa Posición", command=self.abrir_falsa_pos)
        menu.add_command(label="Müller", command=self.abrir_muller)
        
        # Mostrar menú en posic ión del cursor
        try:
            menu.post(self.winfo_pointerx(), self.winfo_pointery())
        finally:
            menu.grab_release()
    
    def abrir_menu_deriv_integ(self):
        """Abre menú desplegable de derivación e integración."""
        menu = tk.Menu(self, tearoff=0, font=('Segoe UI', 11))
        
        # Submenú Interpolación con estructura jerárquica
        menu_interp = tk.Menu(menu, tearoff=0)
        
        # Polinomios interpolantes no equidistantes
        menu_no_equi = tk.Menu(menu_interp, tearoff=0)
        menu_no_equi.add_command(label="Polinomio de Newton", command=self.abrir_dif_div)
        menu_no_equi.add_command(label="Polinomio de Lagrange", command=self.abrir_lagrange)
        menu_interp.add_cascade(label="Polinomios no equidistantes", menu=menu_no_equi)
        
        # Método de Neville
        menu_interp.add_command(label="Método de Neville", command=self.abrir_neville)
        
        menu_interp.add_separator()
        
        # Diferencias finitas (h)
        menu_dif_finitas = tk.Menu(menu_interp, tearoff=0)
        menu_dif_finitas.add_command(label="Polinomio interpolante (Newton)", command=self.abrir_pol_newton_h)
        menu_dif_finitas.add_command(label="Derivada Interpolante", command=self.abrir_deriv_interp)
        menu_interp.add_cascade(label="Diferencias finitas (h)", menu=menu_dif_finitas)
        
        menu.add_cascade(label="📊 Interpolación", menu=menu_interp)
        
        menu.add_separator()
        
        # Submenú Derivación
        menu_deriv = tk.Menu(menu, tearoff=0)
        menu_deriv.add_command(label="2 Puntos", command=self.abrir_deriv_2p)
        menu_deriv.add_command(label="3 Puntos", command=self.abrir_deriv_3p)
        menu_deriv.add_command(label="5 Puntos", command=self.abrir_deriv_5p)
        menu_deriv.add_command(label="Richardson", command=self.abrir_richardson)
        menu.add_cascade(label="📈 Derivación", menu=menu_deriv)
        
        menu.add_separator()
        
        # Submenú Integración con estructura jerárquica
        menu_integ = tk.Menu(menu, tearoff=0)
        
        # Submenú: Reglas Simples
        menu_simples = tk.Menu(menu_integ, tearoff=0)
        menu_simples.add_command(label="Regla del Trapecio", command=self.abrir_trapecio)
        menu_simples.add_command(label="Regla Simpson 1/3", command=self.abrir_simpson13)
        menu_simples.add_command(label="Regla Simpson 3/8", command=self.abrir_simpson38)
        menu_integ.add_cascade(label="📏 Reglas Simples", menu=menu_simples)
        
        # Submenú: Reglas Compuestas
        menu_compuestas = tk.Menu(menu_integ, tearoff=0)
        menu_compuestas.add_command(label="Trapecio Compuesto", command=self.abrir_trapecio_compuesto)
        menu_compuestas.add_command(label="Simpson 1/3 Compuesto", command=self.abrir_simpson13_compuesto)
        menu_compuestas.add_command(label="Simpson 3/8 Compuesto", command=self.placeholder_metodo)
        menu_compuestas.add_command(label="Punto Medio Compuesto", command=self.abrir_punto_medio)
        menu_integ.add_cascade(label="📐 Reglas Compuestas", menu=menu_compuestas)
        
        # Submenú: Métodos Avanzados
        menu_avanzados = tk.Menu(menu_integ, tearoff=0)
        menu_avanzados.add_command(label="Trapecio-Simpson", command=self.abrir_trapecio_simpson)
        menu_avanzados.add_command(label="Integración de Romberg", command=self.abrir_romberg)
        menu_avanzados.add_command(label="Cuadratura Gaussiana", command=self.abrir_cuadratura_gaussiana)
        menu_avanzados.add_command(label="Cuadratura Adaptativa S.1/3", command=self.abrir_cuadratura_adaptativa)
        menu_integ.add_cascade(label="🎓 Métodos Avanzados", menu=menu_avanzados)
        
        menu.add_cascade(label="∫ Integración", menu=menu_integ)
        
        # Mostrar menú
        try:
            menu.post(self.winfo_pointerx(), self.winfo_pointery())
        finally:
            menu.grab_release()
    
    # Métodos para abrir ventanas de ecuaciones
    def abrir_biseccion(self):
        from .ecuaciones.frm_biseccion import FormularioBiseccion
        ventana = FormularioBiseccion(self)
        
    def abrir_newton(self):
        from .ecuaciones.frm_newton_raphson import FormularioNewtonRaphson
        ventana = FormularioNewtonRaphson(self)
        
    def abrir_secante(self):
        from .ecuaciones.frm_secante import FormularioSecante
        ventana = FormularioSecante(self)
        
    def abrir_punto_fijo(self):
        from .ecuaciones.frm_punto_fijo import FormularioPuntoFijo
        ventana = FormularioPuntoFijo(self)
        
    def abrir_falsa_pos(self):
        from .ecuaciones.frm_falsa_posicion import FormularioFalsaPosicion
        ventana = FormularioFalsaPosicion(self)
        
    def abrir_muller(self):
        from .ecuaciones.frm_muller import FormularioMuller
        ventana = FormularioMuller(self)
    
    # Métodos para abrir ventanas de interpolación
    def abrir_lagrange(self):
        from .interpolacion.frm_lagrange import FormularioLagrange
        ventana = FormularioLagrange(self)
        
    def abrir_dif_div(self):
        from .interpolacion.frm_diferencias_divididas import FormularioDiferenciasDivididas
        ventana = FormularioDiferenciasDivididas(self)
    
    def abrir_neville(self):
        from .interpolacion.frm_neville import FormularioNeville
        ventana = FormularioNeville(self)
    
    def abrir_pol_newton_h(self):
        from .interpolacion.frm_newton_diferencias_finitas import FormularioNewtonDiferenciasFinitas
        ventana = FormularioNewtonDiferenciasFinitas(self)
    
    def abrir_deriv_interp(self):
        from .interpolacion.frm_derivada_interpolante import FormularioDerivadaInterpolante
        ventana = FormularioDerivadaInterpolante(self)
    
    # Métodos para abrir ventanas de derivación
    def abrir_deriv_2p(self):
        from .derivacion.frm_derivacion_2puntos import FormularioDerivacion2Puntos
        ventana = FormularioDerivacion2Puntos(self)
        
    def abrir_deriv_3p(self):
        from .derivacion.frm_derivacion_3puntos import FormularioDerivacion3Puntos
        ventana = FormularioDerivacion3Puntos(self)
        
    def abrir_deriv_5p(self):
        from .derivacion.frm_derivacion_5puntos import FormularioDerivacion5Puntos
        ventana = FormularioDerivacion5Puntos(self)
        
    def abrir_richardson(self):
        from .derivacion.frm_richardson import FormularioRichardson
        ventana = FormularioRichardson(self)
    
    # Métodos para abrir ventanas de integración
    def abrir_trapecio(self):
        from .integracion.frm_trapecio import FormularioTrapecio
        ventana = FormularioTrapecio(self)
        
    def abrir_simpson13(self):
        from .integracion.frm_simpson13 import FormularioSimpson13
        ventana = FormularioSimpson13(self)
        
    def abrir_simpson38(self):
        from .integracion.frm_simpson38 import FormularioSimpson38
        ventana = FormularioSimpson38(self)
        
    def abrir_romberg(self):
        from .integracion.frm_romberg import FormularioRomberg
        ventana = FormularioRomberg(self)
    
    def abrir_trapecio_compuesto(self):
        from .integracion.frm_trapecio_compuesto import FormularioTrapecioCompuesto
        ventana = FormularioTrapecioCompuesto(self)
    
    def abrir_simpson13_compuesto(self):
        from .integracion.frm_simpson13_compuesto import FormularioSimpson13Compuesto
        ventana = FormularioSimpson13Compuesto(self)
    
    def abrir_punto_medio(self):
        from .integracion.frm_punto_medio import FormularioPuntoMedio
        ventana = FormularioPuntoMedio(self)

    def abrir_trapecio_simpson(self):
        from .integracion.frm_trapecio_simpson import FormularioTrapecioSimpson
        ventana = FormularioTrapecioSimpson(self)
    
    def abrir_cuadratura_gaussiana(self):
        from .integracion.frm_cuadratura_gaussiana import FormularioCuadraturaGaussiana
        ventana = FormularioCuadraturaGaussiana(self)
    
    def abrir_cuadratura_adaptativa(self):
        from .integracion.frm_cuadratura_adaptativa import FormularioCuadraturaAdaptativa
        ventana = FormularioCuadraturaAdaptativa(self)
    
    def placeholder_metodo(self):
        """Placeholder para métodos no implementados aún."""
        from tkinter import messagebox
        messagebox.showinfo(
            "En desarrollo", 
            "Este método aún no ha sido implementado.\n\nMétodos disponibles actualmente:\n- Trapecio (simple y compuesto)\n- Simpson 1/3 (simple y compuesto)\n- Simpson 3/8 (simple)\n- Romberg",
            parent=self
        )


if __name__ == "__main__":
    app = VentanaPrincipal()
    app.mainloop()
