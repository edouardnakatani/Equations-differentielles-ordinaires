import math
import numpy as np

def euler(a, b, f, y0, h = 0, n = 0):
    if n == 0 and h != 0:
        n = math.ceil((b - a) / h)
    elif n != 0 and h == 0:
        h = (b - a) / n
    else:
        return None
    T = np.linspace(a, b, int(n + 1))
    Y = np.zeros(n + 1)
    Y[0] = y0
    for i in range(n):
        Y[i + 1] = Y[i] + h * f(Y[i])
    return T, Y