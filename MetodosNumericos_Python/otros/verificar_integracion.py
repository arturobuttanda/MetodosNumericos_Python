#!/usr/bin/env python3
"""
Script para probar que Punto Medio está integrado en la GUI.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

print("=" * 70)
print("VERIFICACIÓN: Punto Medio en la interfaz gráfica")
print("=" * 70)
print()

# Test 1: Importar la ventana principal
print("1. Importando ventana principal...")
try:
    from gui.ventana_principal import VentanaPrincipal
    print("   ✅ VentanaPrincipal importada correctamente")
except Exception as e:
    print(f"   ❌ Error: {e}")
    sys.exit(1)

# Test 2: Importar el formulario
print("\n2. Importando FormularioPuntoMedio...")
try:
    from gui.integracion.frm_punto_medio import FormularioPuntoMedio
    print("   ✅ FormularioPuntoMedio importada correctamente")
except Exception as e:
    print(f"   ❌ Error: {e}")
    sys.exit(1)

# Test 3: Importar funciones de backend
print("\n3. Importando funciones de integración...")
try:
    from backend.integracion import punto_medio_compuesto, calcular_cota_error_punto_medio
    print("   ✅ Funciones de integración importadas correctamente")
except Exception as e:
    print(f"   ❌ Error: {e}")
    sys.exit(1)

# Test 4: Verificar que el método existe en la ventana principal
print("\n4. Verificando que el método abrir_punto_medio existe...")
try:
    # Crear instancia sin mostrar GUI
    import tkinter as tk
    root = tk.Tk()
    root.withdraw()  # Ocultar ventana
    
    app = VentanaPrincipal()
    app.withdraw()  # Ocultar ventana
    
    if hasattr(app, 'abrir_punto_medio'):
        print("   ✅ Método abrir_punto_medio encontrado en VentanaPrincipal")
    else:
        print("   ❌ Método abrir_punto_medio NO encontrado")
        sys.exit(1)
    
    app.destroy()
    root.destroy()
except Exception as e:
    print(f"   ❌ Error: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

# Test 5: Prueba rápida de funcionalidad
print("\n5. Probando funcionalidad del backend...")
try:
    resultado = punto_medio_compuesto("x**2", 0, 1, 10)
    cota = calcular_cota_error_punto_medio("x**2", 0, 1, 10)
    print(f"   ✅ Cálculo exitoso:")
    print(f"      I ≈ {resultado:.10f}")
    print(f"      Cota: {cota:.6E}")
except Exception as e:
    print(f"   ❌ Error: {e}")
    sys.exit(1)

print("\n" + "=" * 70)
print("✅ TODAS LAS VERIFICACIONES PASARON")
print("=" * 70)
print()
print("El método 'Punto Medio Compuesto' ya está disponible en la interfaz gráfica.")
print("Solo tienes que ejecutar la aplicación y hacer clic en:")
print("  Menú → Integración → Reglas Compuestas → Punto Medio Compuesto")
print()
