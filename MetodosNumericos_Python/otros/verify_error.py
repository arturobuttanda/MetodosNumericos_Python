
import numpy as np
import sympy as sp

def verify():
    print("--- VERIFICACIÓN MATEMÁTICA ---")
    print("Función: cos(8x + 5)")
    print("Intervalo: [0, 2]")
    print("Segmentos (n): 4")
    
    # 1. Integral Exacta
    x = sp.Symbol('x')
    expr = sp.cos(8*x + 5)
    integral_symbolic = sp.integrate(expr, x)
    
    # F(b) - F(a)
    F_b = integral_symbolic.subs(x, 2).evalf()
    F_a = integral_symbolic.subs(x, 0).evalf()
    exacta = float(F_b - F_a)
    
    print(f"\n1. INTEGRAL EXACTA:")
    print(f"   Primitiva: {integral_symbolic}")
    print(f"   F(2) = {F_b}")
    print(f"   F(0) = {F_a}")
    print(f"   Resultado Exacto = {exacta:.10f}")
    
    # 2. Aproximación Simpson 1/3
    # Puntos: 0, 0.5, 1.0, 1.5, 2.0
    h = 0.5
    x_vals = [0, 0.5, 1.0, 1.5, 2.0]
    y_vals = [np.cos(8*xi + 5) for xi in x_vals]
    
    print(f"\n2. APROXIMACIÓN SIMPSON 1/3 (n=4):")
    print(f"   Puntos: {x_vals}")
    print(f"   Valores f(x): {y_vals}")
    
    # Formula: h/3 * (y0 + 4y1 + 2y2 + 4y3 + y4)
    suma = y_vals[0] + 4*y_vals[1] + 2*y_vals[2] + 4*y_vals[3] + y_vals[4]
    approx = (h / 3) * suma
    print(f"   Suma ponderada: {suma}")
    print(f"   Resultado Aproximado = {approx:.10f}")
    
    # 3. Error Real
    error_real = abs(exacta - approx)
    print(f"\n3. ERROR REAL:")
    print(f"   |Exacta - Aproximada| = |{exacta:.10f} - ({approx:.10f})|")
    print(f"   Error Real = {error_real:.10f}")
    
    # 4. Análisis Cota Teórica
    print(f"\n4. ANÁLISIS COTA TEÓRICA:")
    print(f"   Fórmula: Et <= (b-a)*h^4 / 180 * max|f''''(x)|")
    
    d4 = sp.diff(expr, x, 4)
    print(f"   Derivada 4ta: {d4}")
    # f''''(x) = 4096 * cos(8x+5)
    # Max valor de cos es 1
    max_d4 = 4096
    print(f"   Máximo de |f''''(x)| = {max_d4}")
    
    cota = (2.0 * (0.5)**4 / 180.0) * max_d4
    print(f"   Cota Calculada = {cota:.10f}")
    
    print(f"\n5. COMPARACIÓN CON C#:")
    c_sharp_ea = 0.3116607
    print(f"   C# Ea reportado: {c_sharp_ea}")
    print(f"   Error Real ({error_real:.5f}) > C# Ea ({c_sharp_ea})")
    print(f"   CONCLUSIÓN: El valor de C# es matemáticamente imposible como cota de error,")
    print(f"   porque es MENOR que el error real que se está cometiendo.")

if __name__ == "__main__":
    verify()
