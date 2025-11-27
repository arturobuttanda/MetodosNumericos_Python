import sys
import os
# Añadir la carpeta actual (paquete) al path
pkg_dir = os.path.dirname(os.path.abspath(__file__))
if pkg_dir not in sys.path:
    sys.path.insert(0, pkg_dir)

from backend.integracion import calcular_cota_error_punto_medio, punto_medio_compuesto
from backend.utils import get_sympy_expression
import sympy as sp

func = 'ln(x)'
a,b,n = 0,2,4
print('func:', func, 'a=', a, 'b=', b, 'n=', n)
try:
    print('I approx:', punto_medio_compuesto(func, a, b, n))
except Exception as e:
    print('punto_medio_compuesto error', e)

try:
    print('cota:', calcular_cota_error_punto_medio(func, a, b, n))
except Exception as e:
    print('calcular_cota error', e)

x = sp.Symbol('x')
try:
    expr = get_sympy_expression(func)
    prim = sp.integrate(expr, x)
    print('primitive:', prim)
    valb = sp.limit(prim, x, b, dir='-')
    vala = sp.limit(prim, x, a, dir='+')
    print('F(b):', valb.evalf(), 'F(a):', vala.evalf(), 'I exact:', (valb - vala).evalf())
except Exception as e:
    print('symbolic error', e)
