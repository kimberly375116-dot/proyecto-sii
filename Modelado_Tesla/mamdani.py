"""Control difuso Mamdani para calcular la intensidad de frenado."""
import json
from pathlib import Path
import numpy as np
from .funciones_membresia import triangular, trapezoidal

BASE = Path(__file__).resolve().parent

def cargar_datos():
    with (BASE / "datos_tesla.json").open(encoding="utf-8") as archivo:
        return json.load(archivo)

def membresia(valor, conjunto):
    tipo = conjunto["tipo"]
    p = conjunto["parametros"]
    if tipo == "triangular":
        return float(triangular([valor], *p)[0])
    if tipo == "trapezoidal":
        return float(trapezoidal([valor], *p)[0])
    raise ValueError(f"Tipo de conjunto no reconocido: {tipo}")

class ControladorMamdani:
    """Inferencia min-max y desfusificacion por centroide."""
    def __init__(self, datos=None):
        self.datos = datos or cargar_datos()
        self.entrada = self.datos["conjuntos_difusos"]
        self.salida = self.datos["mamdani"]
        self.umbral = self.salida["umbral_frenado"]

    def evaluar(self, distancia, obstaculo=False, carril_visible=True):
        distancia = float(np.clip(distancia, *self.datos["universo"]))
        mu_bajo = membresia(distancia, self.entrada["bajo"])
        mu_medio = membresia(distancia, self.entrada["medio"])
        mu_alto = membresia(distancia, self.entrada["alto"])

        # Reglas Mamdani: peligro/obstaculo/carril no visible => frenado fuerte.
        fuerza_fuerte = max(mu_bajo, float(bool(obstaculo)), float(not carril_visible))
        fuerza_moderada = mu_medio
        fuerza_nula = mu_alto if not obstaculo and carril_visible else 0.0

        universo = np.linspace(*self.salida["universo"], 1001)
        conjuntos = self.salida["conjuntos"]
        agregado = np.zeros_like(universo)
        reglas = [("ninguno", fuerza_nula), ("moderado", fuerza_moderada), ("fuerte", fuerza_fuerte)]
        for nombre, fuerza in reglas:
            conjunto = conjuntos[nombre]
            p = conjunto["parametros"]
            curva = (triangular(universo, *p) if conjunto["tipo"] == "triangular"
                     else trapezoidal(universo, *p))
            agregado = np.maximum(agregado, np.minimum(curva, fuerza))

        area = np.sum(agregado)
        intensidad = 0.0 if area == 0 else float(np.sum(universo * agregado) / area)
        return {"intensidad": intensidad, "frenar": intensidad >= self.umbral,
                "membresias": {"bajo": mu_bajo, "medio": mu_medio, "alto": mu_alto},
                "reglas": {"ninguno": fuerza_nula, "moderado": fuerza_moderada, "fuerte": fuerza_fuerte}}
