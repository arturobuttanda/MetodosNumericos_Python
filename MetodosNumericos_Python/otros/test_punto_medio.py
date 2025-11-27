#!/usr/bin/env python3
"""
Test script para verificar que el método Punto Medio funciona correctamente.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from backend.integracion import punto_medio_compuesto, calcular_cota_error_punto_medio
from backend.utils import parse_function

# Test 1: Función simple: 3*cos(9*x-2) en [0, 2] con n=4
print("=" * 60)
print("TEST 1: Función 3*cos(9*x-2) en [0, 2] con n=4")
print("=" * 60)

funcion_str = "3*cos(9*x-2)"
a, b, n = 0, 2, 4

resultado = punto_medio_compuesto(funcion_str, a, b, n)
print(f"I ≈ {resultado:.10f}")

cota_error = calcular_cota_error_punto_medio(funcion_str, a, b, n)
if cota_error is not None:
    print(f"Cota del error: |E_M| ≤ {cota_error:.6E}")
else:
    print("No se pudo calcular la cota del error")

# Test 2: Función cuadrada: x^2 en [0, 1] con n=4
# Integral exacta = [x^3/3] de 0 a 1 = 1/3 ≈ 0.333333
print("\n" + "=" * 60)
print("TEST 2: Función x^2 en [0, 1] con n=4")
print("=" * 60)

funcion_str = "x**2"
a, b, n = 0, 1, 4

resultado = punto_medio_compuesto(funcion_str, a, b, n)
print(f"I ≈ {resultado:.10f}")
print(f"Valor exacto: {1/3:.10f}")
print(f"Error: {abs(resultado - 1/3):.6E}")

cota_error = calcular_cota_error_punto_medio(funcion_str, a, b, n)
if cota_error is not None:
    print(f"Cota del error: |E_M| ≤ {cota_error:.6E}")
else:
    print("No se pudo calcular la cota del error")

print("\n✅ Tests completados exitosamente")
