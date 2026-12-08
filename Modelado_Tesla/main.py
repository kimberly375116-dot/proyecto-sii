"""Muestra los universos, conjuntos difusos y cortes alfa del modelo Tesla."""
import json
from pathlib import Path
BASE=Path(__file__).resolve().parent

def corte_trapezoidal(a,b,c,d,alfa):
    return a+alfa*(b-a), d-alfa*(d-c)
def corte_triangular(a,b,c,alfa):
    return a+alfa*(b-a), c-alfa*(c-b)
def calcular_cortes(datos):
    print("\nCALCULO DE CORTES ALFA")
    print("="*65)
    print(f"{'Alfa':<10}{'Bajo':<18}{'Medio':<18}{'Alto':<18}")
    for alfa in datos["alfa_cortes"]:
        valores=[]
        for nombre in ("bajo","medio","alto"):
            c=datos["conjuntos_difusos"][nombre]; p=c["parametros"]
            if c["tipo"]=="trapezoidal": izq,der=corte_trapezoidal(*p,alfa)
            else: izq,der=corte_triangular(*p,alfa)
            valores.append(f"[{izq:.2f}, {der:.2f}]")
        print(f"{alfa:<10.1f}{valores[0]:<18}{valores[1]:<18}{valores[2]:<18}")
def main():
    with (BASE/"datos_tesla.json").open(encoding="utf-8") as f: datos=json.load(f)
    print("SISTEMA INTELIGENTE DE CONDUCCION TESLA")
    print("Ubicacion:",datos["ubicacion"]); print("Variable:",datos["variable"],"(",datos["unidad"],")")
    print("Universo:",datos["universo"]); print("Conjuntos:")
    for n,c in datos["conjuntos_difusos"].items(): print(n,c["tipo"],c["parametros"])
    calcular_cortes(datos)
if __name__=="__main__": main()
