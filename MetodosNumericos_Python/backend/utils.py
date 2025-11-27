"""
Utilidades para parsing y evaluación de funciones matemáticas.

Este módulo provee herramientas para convertir expresiones matemáticas
en strings a funciones evaluables de Python, con soporte para sintaxis
tanto de Python como de C#.
"""

import sympy as sp
import numpy as np
from typing import Callable, Union, Tuple
import re


def get_sympy_expression(expresion: str) -> sp.Expr:
    """
    Parsea una expresión string a una expresión simbólica de SymPy de forma robusta.
    Maneja multiplicación implícita, prefijos de numpy/math, etc.
    """
    expr_normalizada = expresion.strip()
    
    # 1. Limpiar prefijos de librerías
    expr_normalizada = expr_normalizada.replace("Math.", "").replace("np.", "").replace("math.", "")
    
    # 2. Convertir sintaxis C# y potencias
    expr_normalizada = re.sub(
        r'Pow\s*\(\s*([a-zA-Z_][a-zA-Z0-9_]*)\s*,\s*([\-]?\d+(?:\.\d+)?)\s*\)',
        r'(\1)**(\2)',
        expr_normalizada
    )
    expr_normalizada = expr_normalizada.replace("^", "**")
    
    # 3. Funciones específicas (normalizar variantes como ln(, Ln(, LOG( -> log())
    # Reemplazo case-insensitive para 'ln(' o 'log(' variantes
    expr_normalizada = re.sub(r'(?i)\bln\s*\(', 'log(', expr_normalizada)
    expr_normalizada = re.sub(r'(?i)\blog\s*\(', 'log(', expr_normalizada)
    
    # 4. Multiplicación implícita
    # 4a. Número seguido de letra: 3x -> 3*x
    expr_normalizada = re.sub(r'(\d)([a-zA-Z])', r'\1*\2', expr_normalizada)
    # 4b. Número seguido de paréntesis: 3( -> 3*(
    expr_normalizada = re.sub(r'(\d)(\()', r'\1*\2', expr_normalizada)
    # 4c. Paréntesis seguido de letra: )x -> )*x
    expr_normalizada = re.sub(r'(\))([a-zA-Z])', r'\1*\2', expr_normalizada)
    # 4d. Paréntesis seguido de paréntesis: )( -> )*(
    expr_normalizada = re.sub(r'(\))(\()', r'\1*\2', expr_normalizada)
    
    # 5. Parsear con SymPy
    try:
        x = sp.Symbol('x')
        
        # Contexto local con funciones matemáticas comunes
        local_dict = {
            'x': x,
            'sin': sp.sin, 'cos': sp.cos, 'tan': sp.tan,
            'asin': sp.asin, 'acos': sp.acos, 'atan': sp.atan,
            'sinh': sp.sinh, 'cosh': sp.cosh, 'tanh': sp.tanh,
            'exp': sp.exp, 'log': sp.log, 'ln': sp.log,
            'sqrt': sp.sqrt, 'abs': sp.Abs,
            'pi': sp.pi, 'e': sp.E, 'E': sp.E
        }
        
        expr = sp.sympify(expr_normalizada, locals=local_dict)
        return expr
        
    except Exception as e:
        raise ValueError(f"Error al parsear expresión '{expresion}': {e}")


def parse_function(expresion: str) -> Callable:
    """
    Convierte una expresión matemática string a función evaluable.
    Usa get_sympy_expression para el parsing robusto.
    """
    try:
        expr = get_sympy_expression(expresion)
        x = sp.Symbol('x')
        
        # Lambdify para evaluación rápida con NumPy
        funcion = sp.lambdify(
            x,
            expr,
            modules=[
                'numpy',
                {
                    'ln': np.log,
                    'log': np.log,
                    'pi': np.pi,
                    'e': np.e
                }
            ]
        )
        
        return funcion
    except Exception as e:
        raise ValueError(f"Error al generar función evaluable: {e}")



def validar_entradas(*valores: str) -> Tuple[bool, str]:
    """
    Valida que todos los inputs sean conver convertibles a números.
    
    Args:
        *valores: Valores string a validar
        
    Returns:
        Tupla (es_valido, mensaje_error)
        
    Examples:
        >>> validar_entradas("1.5", "2.3", "0.001")
        (True, "")
        
        >>> validar_entradas("abc", "2.3")
        (False, "Ingrese valores numéricos válidos")
    """
    try:
        [float(v) for v in valores if v.strip()]
        return True, ""
    except ValueError:
        return False, "Ingrese valores numéricos válidos"


def formatear_numero(numero: float, decimales: int = 6) -> str:
    """
    Formatea un número con cantidad específica de decimales.
    
    Args:
        numero: Número a formatear
        decimales: Cantidad de decimales
        
    Returns:
        String formateado
    """
    return f"{numero:.{decimales}f}"
