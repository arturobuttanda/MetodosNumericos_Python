"""
Métodos numéricos para encontrar raíces de ecuaciones de una variable.

Este módulo implementa 6 métodos numéricos clásicos para encontrar
raíces de ecuaciones no lineales.
"""

from dataclasses import dataclass
from typing import Callable, Union, List, Tuple
import numpy as np
from .utils import parse_function


# ==================== ESTRUCTURAS DE DATOS ====================

@dataclass
class IteracionBiseccion:
    """Datos de una iteración del método de bisección."""
    i: int
    a: float
    c: float
    b: float
    fa: float
    fc: float
    fb: float
    error: float


@dataclass
class IteracionFalsaPosicion:
    """Datos de una iteración del método de falsa posición."""
    i: int
    xl: float
    xr: float
    xu: float
    fl: float
    fr: float
    fu: float
    error: float
    il: int
    iu: int


@dataclass
class IteracionNewtonRaphson:
    """Datos de una iteración del método de Newton-Raphson."""
    i: int
    xn: float
    fxn: float
    fpxn: float
    error: float


@dataclass
class IteracionSecante:
    """Datos de una iteración del método de la secante."""
    i: int
    a: float
    b: float
    c: float
    fa: float
    fb: float
    fc: float
    error: float


@dataclass
class IteracionPuntoFijo:
    """Datos de una iteración del método de punto fijo."""
    i: int
    xn: float
    xn1: float
    error: float


@dataclass
class IteracionMuller:
    """Datos de una iteración del método de Müller."""
    i: int
    x0: complex
    x1: complex
    x2: complex
    raiz: complex
    error: complex


# ==================== MÉTODOS NUMÉRICOS ====================

def biseccion(
    funcion: Union[str, Callable],
    xl: float,
    xu: float,
    error_max: float = 0.001,
    max_iter: int = 100
) -> Tuple[bool, float, List[IteracionBiseccion]]:
    """
    Método de bisección para encontrar raíces.
    
    El método de bisección divide iterativamente el intervalo [xl, xu]
    donde la función cambia de signo, garantizando convergencia si existe
    una raíz en el intervalo inicial.
    
    Args:
        funcion: Expresión string o función callable
        xl: Límite inferior del intervalo
        xu: Límite superior del intervalo
        error_max: Error máximo permitido (%)
        max_iter: Número máximo de iteraciones
        
    Returns:
        Tupla (exito, raiz, lista_iteraciones)
        
    Examples:
        >>> exito, raiz, iters = biseccion("x**3 - 2*x - 5", 2, 3)
        >>> print(f"Raíz: {raiz:.6f}")
        Raíz: 2.094551
    """
    if isinstance(funcion, str):
        f = parse_function(funcion)
    else:
        f = funcion
    
    iteraciones = []
    iter_count = 0
    fl = f(xl)
    xr = 0
    xrold = 0
    
    while iter_count < max_iter:
        xrold = xr
        xr = (xl + xu) / 2
        fr = f(xr)
        iter_count += 1
        
        # Error aproximado porcentual
        ea = abs((xr - xrold) / xr) * 100 if xr != 0 else 0
        
        test = fl * fr
        
        iteraciones.append(IteracionBiseccion(
            i=iter_count,
            a=xl,
            c=xr,
            b=xu,
            fa=fl,
            fc=fr,
            fb=f(xu),
            error=ea
        ))
        
        if test < 0:
            xu = xr
        elif test > 0:
            xl = xr
            fl = fr
        else:
            ea = 0
        
        if ea < error_max:
            return (True, xr, iteraciones)
    
    return (False, xr, iteraciones)


def falsa_posicion(
    funcion: Union[str, Callable],
    xl: float,
    xu: float,
    error_max: float = 0.001,
    max_iter: int = 100
) -> Tuple[bool, float, List[IteracionFalsaPosicion]]:
    """
    Método de la falsa posición (regula falsi).
    
    Similar a bisección pero usa interpolación lineal en lugar de
    punto medio, generalmente converge más rápido.
    
    Args:
        funcion: Expresión string o función callable
        xl: Límite inferior del intervalo
        xu: Límite superior del intervalo
        error_max: Error máximo permitido (%)
        max_iter: Número máximo de iteraciones
        
    Returns:
        Tupla (exito, raiz, lista_iteraciones)
    """
    if isinstance(funcion, str):
        f = parse_function(funcion)
    else:
        f = funcion
    
    iteraciones = []
    iter_count = 0
    fl = f(xl)
    fu = f(xu)
    xr = 0
    xrold = 0
    il = 0
    iu = 0
    
    while iter_count < max_iter:
        xrold = xr
        xr = xu - fu * (xl - xu) / (fl - fu)
        fr = f(xr)
        iter_count += 1
        
        # Error aproximado porcentual
        ea = abs((xr - xrold) / xr) * 100 if xr != 0 else 0
        
        test = fl * fr
        
        if test < 0:
            xu = xr
            fu = f(xu)
            iu = 0
            il += 1
            if il >= 2:
                fl /= 2
        elif test > 0:
            xl = xr
            fl = f(xl)
            il = 0
            iu += 1
            if iu >= 2:
                fu /= 2
        else:
            ea = 0
        
        iteraciones.append(IteracionFalsaPosicion(
            i=iter_count,
            xl=xl,
            xr=xr,
            xu=xu,
            fl=fl,
            fr=fr,
            fu=fu,
            error=ea,
            il=il,
            iu=iu
        ))
        
        if ea < error_max:
            return (True, xr, iteraciones)
    
    return (False, xr, iteraciones)


def newton_raphson(
    funcion: Union[str, Callable],
    x0: float,
    error_max: float = 0.001,
    max_iter: int = 100
) -> Tuple[bool, float, List[IteracionNewtonRaphson]]:
    """
    Método de Newton-Raphson para encontrar raíces.
    
    Usa la derivada de la función para convergencia cuadrática.
    Requiere un punto inicial cercano a la raíz.
    
    Args:
        funcion: Expresión string o función callable
        x0: Punto inicial
        error_max: Error máximo permitido
        max_iter: Número máximo de iteraciones
        
    Returns:
        Tupla (exito, raiz, lista_iteraciones)
        
    Examples:
        >>> exito, raiz, _ = newton_raphson("x**2 - 2", 1.5)
        >>> abs(raiz - np.sqrt(2)) < 0.0001
        True
    """
    if isinstance(funcion, str):
        import sympy as sp
        x_sym = sp.Symbol('x')
        expr = sp.sympify(funcion.replace("^", "**"))
        derivada_expr = sp.diff(expr, x_sym)
        
        f = sp.lambdify(x_sym, expr, modules=['numpy'])
        fp = sp.lambdify(x_sym, derivada_expr, modules=['numpy'])
    else:
        raise ValueError("Newton-Raphson requiere expresión string para calcular derivada")
    
    iteraciones = []
    xn = x0
    
    for i in range(1, max_iter + 1):
        fxn = f(xn)
        fpxn = fp(xn)
        
        if abs(fpxn) < 1e-10:
            return (False, xn, iteraciones)
        
        xn1 = xn - fxn / fpxn
        error_actual = abs(xn1 - xn)
        
        iteraciones.append(IteracionNewtonRaphson(
            i=i,
            xn=xn,
            fxn=fxn,
            fpxn=fpxn,
            error=error_actual
        ))
        
        if error_actual < error_max:
            return (True, xn1, iteraciones)
        
        xn = xn1
    
    return (False, xn, iteraciones)


def secante(
    funcion: Union[str, Callable],
    a: float,
    b: float,
    error_max: float = 0.001,
    max_iter: int = 100
) -> Tuple[bool, float, List[IteracionSecante]]:
    """
    Método de la secante para encontrar raíces.
    
    Similar a Newton-Raphson pero aproxima la derivada usando
    diferencias finitas, no requiere derivada analítica.
    
    Args:
        funcion: Expresión string o función callable
        a: Primer punto inicial
        b: Segundo punto inicial
        error_max: Error máximo permitido
        max_iter: Número máximo de iteraciones
        
    Returns:
        Tupla (exito, raiz, lista_iteraciones)
    """
    if isinstance(funcion, str):
        f = parse_function(funcion)
    else:
        f = funcion
    
    iteraciones = []
    fa = f(a)
    fb = f(b)
    
    for i in range(1, max_iter + 1):
        if abs(fb - fa) < 1e-10:
            return (False, b, iteraciones)
        
        c = b - fb * (b - a) / (fb - fa)
        fc = f(c)
        error_actual = abs(c - b)
        
        iteraciones.append(IteracionSecante(
            i=i,
            a=a,
            b=b,
            c=c,
            fa=fa,
            fb=fb,
            fc=fc,
            error=error_actual
        ))
        
        if error_actual < error_max or abs(fc) < 1e-10:
            return (True, c, iteraciones)
        
        a = b
        fa = fb
        b = c
        fb = fc
    
    return (False, b, iteraciones)


def punto_fijo(
    funcion: Union[str, Callable],
    x0: float,
    error_max: float = 0.001,
    max_iter: int = 100
) -> Tuple[bool, float, List[IteracionPuntoFijo]]:
    """
    Método del punto fijo para encontrar raíces.
    
    Reescribe f(x) = 0 como x = g(x) e itera xₙ₊₁ = g(xₙ).
    La función debe estar en la forma g(x), no f(x) = 0.
    
    Args:
        funcion: Expresión g(x) tal que x = g(x) es la raíz buscada
        x0: Punto inicial
        error_max: Error máximo permitido (%)
        max_iter: Número máximo de iteraciones
        
    Returns:
        Tupla (exito, raiz, lista_iteraciones)
        
    Examples:
        >>> # Para x^2 - 2 = 0, reescribimos como x = sqrt(2 + x - x)
        >>> # o mejor: x = (2 + x) / 2 no funciona
        >>> # Mejor: x^2 = 2 -> x = 2/x (no converge para todos los x0)
    """
    if isinstance(funcion, str):
        g = parse_function(funcion)
    else:
        g = funcion
    
    iteraciones = []
    xr = x0
    
    for iter_count in range(1, max_iter + 1):
        xrold = xr
        xr = g(xrold)
        
        # Error aproximado porcentual
        ea = abs((xr - xrold) / xr) * 100 if abs(xr) > 1e-10 else 0
        
        iteraciones.append(IteracionPuntoFijo(
            i=iter_count,
            xn=xrold,
            xn1=xr,
            error=ea
        ))
        
        if ea < error_max:
            return (True, xr, iteraciones)
    
    return (False, xr, iteraciones)


def muller(
    funcion: Union[str, Callable],
    x0: complex,
    x1: complex,
    x2: complex,
    error_max: float = 0.001,
    max_iter: int = 100
) -> Tuple[bool, complex, List[IteracionMuller]]:
    """
    Método de Müller para encontrar raíces (reales o complejas).
    
    Usa interpolación parabólica para encontrar raíces, puede
    encontrar raíces complejas partiendo de puntos reales.
    
    Args:
        funcion: Expresión string o función callable
        x0: Primer punto inicial
        x1: Segundo punto inicial
        x2: Tercer punto inicial
        error_max: Error máximo permitido
        max_iter: Número máximo de iteraciones
        
    Returns:
        Tupla (exito, raiz, lista_iteraciones)
    """
    if isinstance(funcion, str):
        import sympy as sp
        x_sym = sp.Symbol('x')
        expr = sp.sympify(funcion.replace("^", "**"))
        
        def f(x):
            if isinstance(x, complex):
                return complex(expr.subs(x_sym, x))
            return float(expr.subs(x_sym, x))
    else:
        f = funcion
    
    iteraciones = []
    x3 = x2
    
    for i in range(1, max_iter + 1):
        h1 = x1 - x0
        h2 = x2 - x1
        d1 = (f(x1) - f(x0)) / h1
        d2 = (f(x2) - f(x1)) / h2
        a = (d2 - d1) / (h2 + h1)
        b = a * h2 + d2
        c = f(x2)
        
        # Calcular radicando
        rad = np.sqrt(b * b - 4 * a * c)
        
        # Elegir denominador con mayor magnitud
        den = (b + rad) if abs(b + rad) > abs(b - rad) else (b - rad)
        
        if abs(den) < 1e-10:
            return (False, x3, iteraciones)
        
        x3 = x2 + (-2 * c) / den
        error_actual = abs(x3 - x2)
        
        iteraciones.append(IteracionMuller(
            i=i,
            x0=x0,
            x1=x1,
            x2=x2,
            raiz=x3,
            error=error_actual
        ))
        
        if error_actual < error_max:
            return (True, x3, iteraciones)
        
        x0 = x1
        x1 = x2
        x2 = x3
    
    return (False, x3, iteraciones)
