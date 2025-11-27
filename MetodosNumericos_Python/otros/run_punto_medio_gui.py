#!/usr/bin/env python3
"""
Script para ejecutar la GUI de Punto Medio.
"""

import sys
import os
import tkinter as tk

# Agregar la carpeta raíz al path
sys.path.insert(0, os.path.dirname(__file__))

# Importar el formulario
from gui.integracion.frm_punto_medio import FormularioPuntoMedio

def main():
    # Crear ventana principal
    root = tk.Tk()
    root.title("Métodos Numéricos - Regla del Punto Medio")
    root.geometry("200x100")
    
    def abrir_punto_medio():
        FormularioPuntoMedio(root)
    
    # Botón para abrir el formulario
    btn = tk.Button(root, text="Abrir Regla del Punto Medio", command=abrir_punto_medio, font=('Arial', 12))
    btn.pack(padx=20, pady=20, expand=True)
    
    root.mainloop()

if __name__ == '__main__':
    main()
