"""
Métodos numéricos de interpolación.

Implementa métodos de interpolación polynomial usando scipy
para máxima eficiencia, con wrappers que retornan información adicional.
"""

from typing import Tuple, List
import numpy as np
from scipy.interpolate import lagrange, CubicSpline
from dataclasses import dataclass


@dataclass
class ResultadoInterpolacion:
    """Resultado de una interpolación."""
    valor_interpolado: float
    polinomio_str: str
    puntos_x: np.ndarray
    puntos_y: np.ndarray


def interpolacion_lagrange(
    x_data: np.ndarray,
    y_data: np.ndarray,
    x_interpolar: float
) -> ResultadoInterpolacion:
    """
    Interpolación usando polinomios de Lagrange.
   
    Utiliza scipy para cálculos optimizados.
    
    Args:
        x_data: Puntos x conocidos (array numpy)
        y_data: Valores y conocidos (array numpy)
        x_interpolar: Punto donde interpolar
        
    Returns:
        ResultadoInterpolacion con valor y representación del polinomio
        
    Examples:
        >>> x = np.array([1, 2, 3])
        >>> y = np.array([1, 4, 9])
        >>> resultado = interpolacion_lagrange(x, y, 2.5)
        >>> print(f"Valor interpolado: {resultado.valor_interpolado:.4f}")
        Valor interpolado: 6.2500
    """
    # Crear polinomio de Lagrange
    poly = lagrange(x_data, y_data)
    
    # Evaluar en x_interpolar
    valor = float(poly(x_interpolar))
    
    # Representación string del polinomio
    polinomio_str = np.poly1d(poly).__str__()
    
    return ResultadoInterpolacion(
        valor_interpolado=valor,
        polinomio_str=polinomio_str,
        puntos_x=x_data,
        puntos_y=y_data
    )


def diferencias_divididas(
    x_data: np.ndarray,
    y_data: np.ndarray,
    x_interpolar: float
) -> Tuple[float, np.ndarray, str]:
    """
    Interpolación usando diferencias divididas de Newton.
    
    Args:
        x_data: Puntos x conocidos
        y_data: Valores y conocidos
        x_interpolar: Punto donde interpolar
        
    Returns:
        Tupla (valor_interpolado, tabla_diferencias, polinomio_str)
    """
    n = len(x_data)
    tabla = np.zeros((n, n))
    
    # Primera columna con valores de y
    tabla[:, 0] = y_data
    
    # Calcular diferencias divididas
    for j in range(1, n):
        for i in range(n - j):
            tabla[i, j] = (tabla[i + 1, j - 1] - tabla[i, j - 1]) / (x_data[i + j] - x_data[i])
    
    # Evaluar polinomio en x_interpolar
    resultado = tabla[0, 0]
    producto = 1.0
    polinomio_str = f"{tabla[0, 0]:.4f}"
    
    for i in range(1, n):
        producto *= (x_interpolar - x_data[i - 1])
        resultado += tabla[0, i] * producto
        polinomio_str += f" + {tabla[0, i]:.4f}"
        for j in range(i):
            polinomio_str += f" * (x - {x_data[j]})"
    
    return resultado, tabla, polinomio_str


def neville(
    x_data: np.ndarray,
    y_data: np.ndarray,
    x_interpolar: float
) -> Tuple[float, np.ndarray]:
    """
    Interpolación usando el método de Neville.
    
    Construye tabla triangular Q[i,j] donde:
    - Q[i,0] = y[i]
    - Q[i,j] = ((x - x[i-j]) * Q[i,j-1] - (x - x[i]) * Q[i-1,j-1]) / (x[i] - x[i-j])
    
    Args:
        x_data: Puntos x conocidos
        y_data: Valores y conocidos
        x_interpolar: Punto donde interpolar
        
    Returns:
        Tupla (valor_interpolado, tabla_Q)
        
    Examples:
        >>> x = np.array([1.0, 1.3, 1.6, 1.9, 2.2])
        >>> y = np.array([0.7652, 0.6201, 0.4554, 0.2818, 0.1104])
        >>> valor, tabla = neville(x, y, 1.5)
        >>> print(f"Valor: {valor:.6f}")
    """
    n = len(x_data)
    Q = np.zeros((n, n))
    
    # Primera columna con valores de y
    Q[:, 0] = y_data
    
    # Construir tabla de Neville
    for j in range(1, n):
        for i in range(j, n):
            numerador = (x_interpolar - x_data[i-j]) * Q[i, j-1] - \
                       (x_interpolar - x_data[i]) * Q[i-1, j-1]
            denominador = x_data[i] - x_data[i-j]
            Q[i, j] = numerador / denominador
    
    # El valor interpolado está en Q[n-1, n-1]
    valor = Q[n-1, n-1]
    
    return valor, Q


def newton_diferencias_finitas(
    x_data: np.ndarray,
    y_data: np.ndarray,
    x_interpolar: float
) -> Tuple[float, np.ndarray, str, float]:
    """
    Polinomio de Newton con diferencias finitas (puntos equidistantes).
    
    Usa diferencias finitas progresivas: Δy, Δ²y, Δ³y, ...
    Cuando h es constante, se puede usar la fórmula simplificada.
    
    Fórmula: P(x) = y₀ + sΔy₀ + s(s-1)/2! Δ²y₀ + s(s-1)(s-2)/3! Δ³y₀ + ...
    donde s = (x - x₀)/h
    
    Args:
        x_data: Puntos x conocidos (deben ser equidistantes)
        y_data: Valores y conocidos
        x_interpolar: Punto donde interpolar
        
    Returns:
        Tupla (valor, tabla_diferencias, polinomio_str, h)
        
    Raises:
        ValueError: Si los puntos no son equidistantes
    """
    n = len(x_data)
    
    # Verificar que los puntos sean equidistantes
    h_vals = np.diff(x_data)
    h = h_vals[0]
    if not np.allclose(h_vals, h, rtol=1e-6):
        raise ValueError("Los puntos deben ser equidistantes para usar diferencias finitas")
    
    # Tabla de diferencias finitas
    tabla = np.zeros((n, n))
    tabla[:, 0] = y_data
    
    # Calcular diferencias finitas progresivas
    for j in range(1, n):
        for i in range(n - j):
            tabla[i, j] = tabla[i + 1, j - 1] - tabla[i, j - 1]
    
    # Calcular s = (x - x₀) / h
    s = (x_interpolar - x_data[0]) / h
    
    # Evaluar polinomio de Newton con diferencias finitas
    resultado = tabla[0, 0]
    s_term = s
    factorial = 1
    
    polinomio_str = f"{tabla[0, 0]:.6f}"
    
    for i in range(1, n):
        factorial *= i
        coef = tabla[0, i] / factorial
        
        # Calcular producto s(s-1)(s-2)...(s-i+1)
        if i > 1:
            for k in range(1, i):
                s_term *= (s - k)
        
        resultado += coef * s_term
        polinomio_str += f" + ({tabla[0, i]:.6f}/{factorial})*s"
        if i > 1:
            polinomio_str += f"*..."
    
    return resultado, tabla, polinomio_str, h


def derivada_interpolante(
    x_data: np.ndarray,
    y_data: np.ndarray,
    x_derivar: float
) -> Tuple[float, str]:
    """
    Calcula derivada usando diferenciación del polinomio interpolante.
    
    1. Construye polinomio interpolante (usando Lagrange)
    2. Deriva simbólicamente con sympy
    3. Evalúa en x_derivar
    
    Args:
        x_data: Puntos x conocidos
        y_data: Valores y conocidos
        x_derivar: Punto donde calcular la derivada
        
    Returns:
        Tupla (valor_derivada, formula_derivada_str)
        
    Examples:
        >>> x = np.array([1, 2, 3, 4])
        >>> y = np.array([1, 4, 9, 16])  # y = x²
        >>> derivada, formula = derivada_interpolante(x, y, 2.5)
        >>> # Debería estar cerca de 2*2.5 = 5
    """
    import sympy as sp
    
    # Crear polinomio de Lagrange
    poly = lagrange(x_data, y_data)
    
    # Convertir a sympy para derivar
    x_sym = sp.Symbol('x')
    
    # Obtener coeficientes del polinomio
    coefs = poly.coefficients()[::-1]  # Invertir para orden ascendente
    
    # Construir expresión sympy
    expr = sum(coef * x_sym**i for i, coef in enumerate(coefs))
    
    # Derivar
    derivada_expr = sp.diff(expr, x_sym)
    
    # Evaluar en x_derivar
    valor_derivada = float(derivada_expr.subs(x_sym, x_derivar))
    
    # Obtener string de la fórmula
    formula_str = str(derivada_expr)
    
    return valor_derivada, formula_str
