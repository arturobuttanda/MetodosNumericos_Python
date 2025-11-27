"""
Métodos numéricos de integración.

Implementa reglas simples y compuestas de integración numérica,
utilizando scipy para optimización cuando es apropiado.
"""

from typing import Callable, Union, Tuple, List
import numpy as np
from scipy.integrate import quad, trapezoid, simpson
from dataclasses import dataclass
from .utils import parse_function


@dataclass
class IteracionRomberg:
    """Iteración del método de Romberg."""
    iteracion: int
    k: int
    j: int
    valor: float


def trapecio_simple(
    funcion: Union[str, Callable],
    a: float,
    b: float
) -> float:
    """
    Regla del trapecio simple.
    
    Args:
        funcion: Función a integrar
        a: Límite inferior
        b: Límite superior
        
    Returns:
        Aproximación de la integral
    """
    if isinstance(funcion, str):
        f = parse_function(funcion)
    else:
        f = funcion
    
    return (b - a) * (f(a) + f(b)) / 2.0


def simpson_13_simple(
    funcion: Union[str, Callable],
    a: float,
    b: float
) -> float:
    """
    Regla de Simpson 1/3 simple.
    
    Args:
        funcion: Función a integrar
        a: Límite inferior
        b: Límite superior
        
    Returns:
        Aproximación de la integral
    """
    if isinstance(funcion, str):
        f = parse_function(funcion)
    else:
        f = funcion
    
    h = (b - a) / 2.0
    x1 = a + h
    
    return 2.0 * h * (f(a) + 4.0 * f(x1) + f(b)) / 6.0


def simpson_38_simple(
    funcion: Union[str, Callable],
    a: float,
    b: float
) -> float:
    """
    Regla de Simpson 3/8 simple.
    
    Args:
        funcion: Función a integrar
        a: Límite inferior
        b: Límite superior
        
    Returns:
        Aproximación de la integral
    """
    if isinstance(funcion, str):
        f = parse_function(funcion)
    else:
        f = funcion
    
    h = (b - a) / 3.0
    
    return 3.0 * h * (f(a) + 3.0*f(a + h) + 3.0*f(a + 2*h) + f(b)) / 8.0


def trapecio_compuesto(
    funcion: Union[str, Callable],
    a: float,
    b: float,
    n: int
) -> float:
    """
    Regla del trapecio compuesta.
    
    Args:
        funcion: Función a integrar
        a: Límite inferior
        b: Límite superior
        n: Número de subintervalos
        
    Returns:
        Aproximación de la integral
    """
    if isinstance(funcion, str):
        f = parse_function(funcion)
    else:
        f = funcion
   
    x_vals = np.linspace(a, b, n + 1)
    y_vals = np.array([f(x) for x in x_vals])
    
    # Usar scipy.integrate.trapezoid para optimización
    return trapezoid(y_vals, x_vals)


def simpson_13_compuesto(
    funcion: Union[str, Callable],
    a: float,
    b: float,
    n: int
) -> float:
    """
    Regla de Simpson 1/3 compuesta.
    
    Args:
        funcion: Función a integrar
        a: Límite inferior
        b: Límite superior
        n: Número de subintervalos (debe ser par)
        
    Returns:
        Aproximación de la integral
    """
    if isinstance(funcion, str):
        f = parse_function(funcion)
    else:
        f = funcion
    
    if n % 2 != 0:
        n += 1  # Asegurar que n es par
    
    x_vals = np.linspace(a, b, n + 1)
    y_vals = np.array([f(x) for x in x_vals])
    
    # Usar scipy.integrate.simpson
    return simpson(y_vals, x=x_vals)


def punto_medio_compuesto(
    funcion: Union[str, Callable],
    a: float,
    b: float,
    n: int
) -> float:
    """
    Regla del punto medio compuesta.
    
    Args:
        funcion: Función a integrar
        a: Límite inferior
        b: Límite superior
        n: Número de subintervalos
        
    Returns:
        Aproximación de la integral
    """
    if isinstance(funcion, str):
        f = parse_function(funcion)
    else:
        f = funcion
    
    h = (b - a) / n
    suma = 0.0
    
    for i in range(n):
        # Punto medio del intervalo [xi, xi+1]
        # xi = a + i*h
        # xi+1 = a + (i+1)*h
        # mid = (xi + xi+1) / 2 = a + i*h + h/2 = a + (i + 0.5)*h
        x_mid = a + (i + 0.5) * h
        suma += f(x_mid)
        
    return h * suma


def calcular_cota_error_punto_medio(
    funcion_str: str,
    a: float,
    b: float,
    n: int
) -> Union[float, None]:
    """
    Calcula la cota del error para la regla del punto medio.
    
    Formula: |E_M| ≤ K(b-a)³/(24n²) donde K = max|f''(x)| en [a,b]
    
    Args:
        funcion_str: Expresión de la función como string
        a: Límite inferior
        b: Límite superior
        n: Número de subintervalos
        
    Returns:
        Cota del error teórico, o None si no se puede calcular
    """
    try:
        import sympy as sp
        from .utils import get_sympy_expression
        
        x = sp.Symbol('x')
        # Convertir string a expresión simbólica usando la función auxiliar
        expr = get_sympy_expression(funcion_str)
        
        # Calcular segunda derivada
        d2_expr = sp.diff(expr, x, 2)
        
        # Compilar para evaluación numérica
        f2_func = sp.lambdify(x, d2_expr, 'numpy')
        
        # Evaluar en muchos puntos para estimar máximo de |f''(x)|
        x_eval = np.linspace(a, b, max(100, n * 10))
        try:
            y_eval = np.abs(f2_func(x_eval))
            max_f2 = np.max(y_eval[~np.isnan(y_eval)])
            
            if max_f2 <= 0 or np.isnan(max_f2) or np.isinf(max_f2):
                return None
        except:
            return None
        
        # Cota del error: |E_M| ≤ K(b-a)³/(24n²)
        h = (b - a) / n
        cota = max_f2 * (b - a) * h * h / 24.0
        
        return cota if not np.isnan(cota) and not np.isinf(cota) else None
    except:
                    # Considerar solo valores finitos (ignorar nan e inf)
                    finite_mask = np.isfinite(y_eval)
                    if not np.any(finite_mask):
                        return None
                    max_f2 = np.max(y_eval[finite_mask])


def calcular_cota_error_segmento(funcion_str: str, a: float, b: float, metodo: str) -> Union[float, None]:
    """
    Calcula una cota de error para un segmento [a,b] según el método indicado.

    Métodos soportados: 'trapecio', 'simpson13', 'simpson38'

    Retorna la cota (float) o None si no puede estimarse.
    """
    try:
        import sympy as sp
        from .utils import get_sympy_expression

        x = sp.Symbol('x')
        expr = get_sympy_expression(funcion_str)

        # Elegir orden de derivada y factor según método
        metodo = metodo.lower()
        if metodo == 'trapecio':
            deriv_order = 2
            # Error para trapecio simple: |E_T| <= (b-a)^3/12 * max|f''(x)|
            factor = (b - a) ** 3 / 12.0
        elif metodo == 'simpson13':
            deriv_order = 4
            # Error Simpson 1/3 simple: |E_S| <= (b-a)^5/2880 * max|f^{(4)}(x)|
            factor = (b - a) ** 5 / 2880.0
        elif metodo == 'simpson38':
            deriv_order = 4
            # Error Simpson 3/8 simple: |E| <= (b-a)^5/6480 * max|f^{(4)}(x)|
            factor = (b - a) ** 5 / 6480.0
        else:
            return None

        d_expr = sp.diff(expr, x, deriv_order)
        d_func = sp.lambdify(x, d_expr, 'numpy')

        # Use same sampling strategy as C# implementation: 40 subintervals (muestras=40 -> 41 points)
        x_eval = np.linspace(a, b, 41)
        y_eval = np.abs(d_func(x_eval))
        finite_mask = np.isfinite(y_eval)
        if not np.any(finite_mask):
            return None
        max_d = np.max(y_eval[finite_mask])
        cota = factor * max_d
        return float(cota)
    except Exception:
        return None


def romberg(
    funcion: Union[str, Callable],
    a: float,
    b: float,
    max_iter: int = 10,
    error_max: float = 1e-6
) -> Tuple[float, List[IteracionRomberg], np.ndarray]:
    """
    Integración de Romberg.
    
    Usa extrapolación de Richardson sobre la regla del trapecio
    para obtener alta precisión.
    
    Args:
        funcion: Función a integrar
        a: Límite inferior
        b: Límite superior
        max_iter: Número máximo de iteraciones
        error_max: Error máximo permitido
        
    Returns:
        Tupla (resultado, iteraciones, tabla_truncada)
    """
    if isinstance(funcion, str):
        f = parse_function(funcion)
    else:
        f = funcion
    
    iteraciones = []
    r = np.zeros((max_iter, max_iter))
    h = b - a
    
    # R(0,0) - Regla del trapecio
    r[0, 0] = h * (f(a) + f(b)) / 2.0
    iteraciones.append(IteracionRomberg(
        iteracion=len(iteraciones) + 1,
        k=0,
        j=0,
        valor=r[0, 0]
    ))
    
    last_i = 0
    for i in range(1, max_iter):
        # Cálculo de R(i,0) usando trapecio compuesto (nuevos puntos)
        suma = 0
        num_puntos = 2 ** (i - 1)
        
        for k in range(1, num_puntos + 1):
            # h representa la longitud del subintervalo actual
            x = a + (k - 0.5) * h
            suma += f(x)
        
        r[i, 0] = (r[i - 1, 0] + h * suma) / 2.0
        iteraciones.append(IteracionRomberg(
            iteracion=len(iteraciones) + 1,
            k=i,
            j=0,
            valor=r[i, 0]
        ))
        
        # Extrapolación de Richardson
        for j in range(1, i + 1):
            factor = 4 ** j
            r[i, j] = (factor * r[i, j - 1] - r[i - 1, j - 1]) / (factor - 1)
            iteraciones.append(IteracionRomberg(
                iteracion=len(iteraciones) + 1,
                k=i,
                j=j,
                valor=r[i, j]
            ))
        
        last_i = i
        # Verificar convergencia (comparar diagonales R(i,i) y R(i-1,i-1))
        if i > 0 and abs(r[i, i] - r[i - 1, i - 1]) < error_max:
            # Devolver sólo la subtabla usada (niveles reales)
            r_trim = r[:i + 1, :i + 1].copy()
            return r[i, i], iteraciones, r_trim
        
        h /= 2.0
    
    # Si no convergió antes, devolver la tabla completa (truncada al tamaño pedido)
    r_trim = r[:max_iter, :max_iter].copy()
    return r[max_iter - 1, max_iter - 1], iteraciones, r_trim


# ==================== CUADRATURA GAUSSIANA ====================

def cuadratura_gaussiana(funcion_str: str, a: float, b: float, n: int) -> Tuple[float, dict]:
    """
    Integración usando Cuadratura Gaussiana de Legendre.
    
    Args:
        funcion_str: Expresión de la función
        a: Límite inferior
        b: Límite superior
        n: Número de puntos (2-6)
        
    Returns:
        Tupla (integral, resultado_dict con detalles)
    """
    if n < 2 or n > 6:
        raise ValueError("El número de puntos debe estar entre 2 y 6")
    
    # Nodos y pesos de Gauss-Legendre para [-1, 1]
    gauss_points = {
        2: (np.array([-0.5773502692, 0.5773502692]), 
            np.array([1.0, 1.0])),
        3: (np.array([-0.7745966692, 0.0, 0.7745966692]), 
            np.array([0.5555555556, 0.8888888889, 0.5555555556])),
        4: (np.array([-0.8611363116, -0.3399810436, 0.3399810436, 0.8611363116]),
            np.array([0.3478548451, 0.6521451549, 0.6521451549, 0.3478548451])),
        5: (np.array([-0.9061798459, -0.5384693101, 0.0, 0.5384693101, 0.9061798459]),
            np.array([0.2369268850, 0.4786286705, 0.5688888889, 0.4786286705, 0.2369268850])),
        6: (np.array([-0.9324695142, -0.6612093865, -0.2386191861, 0.2386191861, 0.6612093865, 0.9324695142]),
            np.array([0.1713244924, 0.3607615730, 0.4679139346, 0.4679139346, 0.3607615730, 0.1713244924]))
    }
    
    nodos, pesos = gauss_points[n]
    f = parse_function(funcion_str)
    
    # Factores de transformación de [-1,1] a [a,b]
    c1 = (b - a) / 2.0
    c2 = (a + b) / 2.0
    
    # Evaluar función en nodos transformados
    valores_funcion = []
    suma_ponderada = 0.0
    
    for i in range(n):
        x_transformado = c1 * nodos[i] + c2
        fx = f(x_transformado)
        valores_funcion.append(fx)
        suma_ponderada += pesos[i] * fx
    
    integral = c1 * suma_ponderada
    
    return integral, {
        'num_puntos': n,
        'nodos': nodos,
        'pesos': pesos,
        'valores_funcion': np.array(valores_funcion),
        'factor_escala': c1,
        'factor_desplazamiento': c2,
        'sumatoria_ponderada': suma_ponderada
    }


def calcular_cota_error_gaussiana(funcion_str: str, a: float, b: float, n: int, muestras: int = 100) -> Union[float, None]:
    """
    Calcula la cota del error para Cuadratura Gaussiana.
    
    Fórmula (22.26): E = [2^(2n+3) × [(n+1)!]^4] / [(2n+3) × [(2n+2)!]^3] × f^(2n+2)(ξ)
    """
    try:
        import sympy as sp
        from .utils import get_sympy_expression
        
        x = sp.Symbol('x')
        expr = get_sympy_expression(funcion_str)
        
        # Calcular derivada de orden 2n+2
        orden_derivada = 2 * n + 2
        d_expr = sp.diff(expr, x, orden_derivada)
        d_func = sp.lambdify(x, d_expr, 'numpy')
        
        # Estimar máximo de |f^(2n+2)|
        x_eval = np.linspace(a, b, muestras + 1)
        y_eval = np.abs(d_func(x_eval))
        finite_mask = np.isfinite(y_eval)
        
        if not np.any(finite_mask):
            return None
            
        max_d = np.max(y_eval[finite_mask])
        
        # Calcular coeficiente del error
        def factorial(k):
            if k <= 1:
                return 1.0
            result = 1.0
            for i in range(2, k + 1):
                result *= i
            return result
        
        numerador = (2 ** (2 * n + 3)) * (factorial(n + 1) ** 4)
        denominador = (2 * n + 3) * (factorial(2 * n + 2) ** 3)
        coeficiente = numerador / denominador
        
        cota = coeficiente * max_d
        return float(cota) if np.isfinite(cota) else None
        
    except:
        return None


# ==================== CUADRATURA ADAPTATIVA ====================

@dataclass
class SegmentoAdaptativo:
    """Segmento en integración adaptativa."""
    a: float
    b: float
    valor: float
    error: float
    nivel: int


def simpson_simple(f: Callable, a: float, b: float) -> float:
    """Simpson 1/3 simple."""
    m = (a + b) / 2.0
    return (b - a) * (f(a) + 4.0 * f(m) + f(b)) / 6.0


def cuadratura_adaptativa(
    funcion_str: str,
    a: float,
    b: float,
    tolerancia: float,
    max_recursion: int = 20
) -> Tuple[float, List[SegmentoAdaptativo], int]:
    """
    Integración adaptativa usando Simpson 1/3.
    
    Returns:
        Tupla (integral, lista_segmentos, num_subdivisiones)
    """
    f = parse_function(funcion_str)
    segmentos = []
    subdivisiones = [0]  # Usar lista para modificar en función anidada
    
    def adapt(ai: float, bi: float, tol: float, depth: int) -> float:
        m = (ai + bi) / 2.0
        
        # Simpson completo
        S = simpson_simple(f, ai, bi)
        
        # Simpson en las dos mitades
        S_left = simpson_simple(f, ai, m)
        S_right = simpson_simple(f, m, bi)
        
        # Error exacto: (1/15) * |S_left + S_right - S|
        error = abs(S_left + S_right - S) / 15.0
        
        # Condición de aceptación
        if error < tol or depth >= max_recursion:
            # Valor corregido
            correction = (S_left + S_right - S) / 15.0
            valor_final = S_left + S_right + correction
            
            # Guardar segmento
            segmentos.append(SegmentoAdaptativo(
                a=ai,
                b=bi,
                valor=valor_final,
                error=error,
                nivel=depth
            ))
            
            return valor_final
        
        # Subdividir
        subdivisiones[0] += 1
        return adapt(ai, m, tol / 2.0, depth + 1) + adapt(m, bi, tol / 2.0, depth + 1)
    
    integral = adapt(a, b, tolerancia, 0)
    
    return integral, segmentos, subdivisiones[0]

