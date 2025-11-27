"""
Métodos Numéricos - Aplicación Python con GUI Tkinter

Punto de entrada principal de la aplicación.
Conversión del proyecto original de C# Windows Forms a Python.

Autor: IA Conversion
Versión: 1.0.0
"""

import sys
import os

# Agregar el directorio actual al path para imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from gui.ventana_principal import VentanaPrincipal


def main():
    """Función principal para ejecutar la aplicación."""
    try:
        app = VentanaPrincipal()
        app.mainloop()
    except Exception as e:
        print(f"Error al iniciar la aplicación: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
