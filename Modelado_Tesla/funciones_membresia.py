"""Funciones de membresia para el sistema inteligente Tesla."""
import numpy as np

def _validar_orden(*valores):
    if any(valores[i] > valores[i+1] for i in range(len(valores)-1)):
        raise ValueError("Los parametros deben estar en orden ascendente.")

def triangular(x, a, b, c):
    """Funcion triangular; admite hombros a == b o b == c."""
    _validar_orden(a, b, c)
    x = np.asarray(x, dtype=float)
    subida = np.ones_like(x) if a == b else (x-a)/(b-a)
    bajada = np.ones_like(x) if b == c else (c-x)/(c-b)
    mu = np.clip(np.minimum(subida, bajada), 0.0, 1.0)
    return np.where((x >= a) & (x <= c), mu, 0.0)

def trapezoidal(x, a, b, c, d):
    """Funcion trapezoidal; admite hombros a == b o c == d."""
    _validar_orden(a, b, c, d)
    x = np.asarray(x, dtype=float)
    subida = np.ones_like(x) if a == b else (x-a)/(b-a)
    bajada = np.ones_like(x) if c == d else (d-x)/(d-c)
    mu = np.clip(np.minimum(np.minimum(subida, bajada), 1.0), 0.0, 1.0)
    return np.where((x >= a) & (x <= d), mu, 0.0)

def gaussiana(x, media, sigma):
    """Funcion gaussiana; sigma debe ser positivo."""
    if sigma <= 0:
        raise ValueError("sigma debe ser mayor que cero")
    x = np.asarray(x, dtype=float)
    return np.exp(-((x-media)**2)/(2*sigma**2))
