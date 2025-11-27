import sys, os
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))
import numpy as np
from backend.utils import parse_function
from backend.integracion import trapecio_simple

func = 'sin(x)'
xs = np.array([0, 0.12, 0.22, 0.32, 0.36, 0.40, 0.44, 0.54, 0.7])
print('xs:', xs)
f = parse_function(func)
ys = np.array([f(x) for x in xs])
print('ys[:5]=', ys[:5])

# run the same segmentation algorithm
i = 0
segmentos = []
total = 0.0
while i < len(xs) - 1:
    if i + 2 < len(xs):
        xseg = xs[i:i+3]
        yseg = ys[i:i+3]
        coef = np.polyfit(xseg, yseg, 2)
        a_coef, b_coef, c_coef = coef[0], coef[1], coef[2]
        def integral_poly(x):
            return a_coef/3.0*x**3 + b_coef/2.0*x**2 + c_coef*x
        val = integral_poly(xseg[2]) - integral_poly(xseg[0])
        segmentos.append(('Simpson (quad fit)', xseg[0], xseg[2], float(val)))
        total += val
        i += 2
    else:
        val = trapecio_simple(lambda t: np.interp(t, xs, ys), xs[i], xs[i+1])
        segmentos.append(('Trapecio', xs[i], xs[i+1], float(val)))
        total += val
        i += 1

print('Segmentos:')
for s in segmentos:
    print(s)
print('Total:', total)
