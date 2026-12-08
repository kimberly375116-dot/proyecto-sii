"""Pruebas automaticas de funciones difusas y controlador Mamdani."""
import sys,json
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT))
from Modelado_Tesla.funciones_membresia import triangular,trapezoidal,gaussiana
from Modelado_Tesla.mamdani import ControladorMamdani
from Conjuntos_Difusos.conjuntos_difusos import union_max,interseccion_min,complemento
def main():
    pruebas=[
      ("triangular pico",triangular([40],10,40,70)[0],1.0),
      ("triangular fuera",triangular([80],10,40,70)[0],0.0),
      ("trapezoidal hombro izquierdo",trapezoidal([0],0,0,25,45)[0],1.0),
      ("trapezoidal hombro derecho",trapezoidal([50],20,30,50,50)[0],1.0),
      ("gaussiana centro",gaussiana([50],50,10)[0],1.0)]
    for nombre,obtenido,esperado in pruebas:
        assert abs(float(obtenido)-esperado)<1e-8,(nombre,obtenido,esperado)
        print("OK:",nombre)
    assert np.allclose(union_max([.2,.7],[.6,.5]),[.6,.7])
    assert np.allclose(interseccion_min([.2,.7],[.6,.5]),[.2,.5])
    assert np.allclose(complemento([.2,.7]),[.8,.3])
    print("OK: operaciones de conjuntos")
    c=ControladorMamdani()
    casos=json.loads((Path(__file__).parent/"datos_prueba.json").read_text(encoding="utf-8"))["casos_mamdani"]
    for caso in casos:
        r=c.evaluar(caso["distancia"],caso["obstaculo"],caso["carril_visible"])
        print(f"Mamdani distancia={caso['distancia']} obstaculo={caso['obstaculo']} carril={caso['carril_visible']} -> intensidad={r['intensidad']:.1f}% frenar={r['frenar']}")
    print("Todas las pruebas finalizaron correctamente.")
if __name__=="__main__": main()
