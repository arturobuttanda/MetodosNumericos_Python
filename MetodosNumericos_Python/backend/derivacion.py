"""
Métodos numéricos de derivación.

Implementa diferencias finitas progresivas, regresivas y centradas
de 2, 3 y 5 puntos, más extrapolación de Richardson.
"""

from typing import Tuple, Optional, Callable
import numpy as np
import sympy as sp


def derivada_2_puntos_progresiva(
    funcion: Callable,
    x0: float,
    h: float
) -> Tuple[float, Optional[float], Optional[float]]:
    """
    Derivada usando diferencia progresiva de 2 puntos.
    
    Fórmula: f'(x) ≈ [f(x+h) - f(x)] / h
    
    Args:
        funcion: Función a derivar
        x0: Punto de evaluación
        h: Tamaño del paso
        
    Returns:
        Tupla (derivada_aproximada, derivada_exacta, error)
    """
    fx0 = funcion(x0)
    fx1 = funcion(x0 + h)
    
    derivada_aprox = (fx1 - fx0) / h
    
    return derivada_aprox, None, None


def derivada_3_puntos_centrada(
    funcion: Callable,
    x0: float,
    h: float
) -> Tuple[float, Optional[float], Optional[float]]:
    """
    Derivada usando diferencia centrada de 3 puntos.
    
    Fórmula: f'(x₀) ≈ [f(x₀+h) - f(x₀-h)] / (2h)
    
    Args:
        funcion: Función a derivar
        x0: Punto de evaluación
        h: Tamaño del paso
        
    Returns:
        Tupla (derivada_aproximada, derivada_exacta, error)
    """
    fx_menos = funcion(x0 - h)
    fx_mas = funcion(x0 + h)
    
    derivada_aprox = (fx_mas - fx_menos) / (2 * h)
    
    return derivada_aprox, None, None


def derivada_5_puntos_centrada(
    funcion: Callable,
    x0: float,
    h: float
) -> Tuple[float, Optional[float], Optional[float]]:
    """
    Derivada usando diferencia centrada de 5 puntos.
    
    Fórmula: f'(x) ≈ [-f(x+2h) + 8f(x+h) - 8f(x-h) + f(x-2h)] / (12h)
    
    Args:
        funcion: Función a derivar
        x0: Punto de evaluación
        h: Tamaño del paso
        
    Returns:
        Tupla (derivada_aproximada, derivada_exacta, error)
    """
    valores = np.array([
        funcion(x0 - 2*h),
        funcion(x0 - h),
        funcion(x0 + h),
        funcion(x0 + 2*h)
    ])
    
    # Fórmula de 5 puntos centrada
    derivada_aprox = (valores[0] - 8*valores[1] + 8*valores[2] - valores[3]) / (12 * h)
    
    return derivada_aprox, None, None


def richardson_derivada(
    funcion: Callable,
    x0: float,
    h: float,
    k: int = 4
) -> Tuple[np.ndarray, float]:
    """
    Extrapolación de Richardson para derivación.
    
    Args:
        funcion: Función a derivar
        x0: Punto donde calcular la derivada
        h: Tamaño inicial del paso
        k: Nivel de extrapolación
        
    Returns:
        Tupla (tabla_richardson, mejor_aproximacion)
    """
    N = np.zeros((k, k))
    
    # Primera columna usando diferencias progresivas
    for i in range(k):
        h_actual = h / (2**i)
        N[i, 0] = (funcion(x0 + h_actual) - funcion(x0)) / h_actual
    
    # Extrapolación de Richardson
    for j in range(1, k):
        for i in range(j, k):
            factor = 4**j
            N[i, j] = N[i, j-1] + (N[i, j-1] - N[i-1, j-1]) / (factor - 1)
    
    mejor_aproximacion = N[k-1, k-1]
    
    return N, mejor_aproximacion
