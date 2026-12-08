"""Genera y guarda las graficas de membresia del modelo Tesla."""
import json
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from funciones_membresia import triangular,trapezoidal,gaussiana
BASE=Path(__file__).resolve().parent
ROOT=BASE.parent
OUT=ROOT/"evidencias"
OUT.mkdir(exist_ok=True)
def main():
    datos=json.loads((BASE/"datos_tesla.json").read_text(encoding="utf-8"))
    x=np.linspace(*datos["universo"],1001)
    fig,ax=plt.subplots(figsize=(9,5))
    for nombre,c in datos["conjuntos_difusos"].items():
        p=c["parametros"]; y=trapezoidal(x,*p) if c["tipo"]=="trapezoidal" else triangular(x,*p)
        ax.plot(x,y,label=nombre.capitalize(),linewidth=2)
    ax.set(title="Conjuntos difusos: distancia de seguridad Tesla",xlabel="Distancia (m)",ylabel="Grado de pertenencia",ylim=(-.03,1.05))
    ax.grid(True); ax.legend(); fig.tight_layout(); fig.savefig(OUT/"conjuntos_distancia_tesla.png",dpi=160); plt.close(fig)
    # Graficas individuales de las tres funciones solicitadas
    x2=np.linspace(0,100,1001)
    funciones=[("triangular",triangular(x2,10,40,70)),("trapezoidal",trapezoidal(x2,10,25,55,70)),("gaussiana",gaussiana(x2,50,12))]
    for nombre,y in funciones:
        fig,ax=plt.subplots(figsize=(8,4)); ax.plot(x2,y,linewidth=2)
        ax.set(title=f"Funcion de membresia {nombre}",xlabel="Universo de discurso",ylabel="Grado de pertenencia",ylim=(-.03,1.05))
        ax.grid(True); fig.tight_layout(); fig.savefig(OUT/f"funcion_{nombre}.png",dpi=160); plt.close(fig)
    print("Graficas guardadas en:",OUT)
if __name__=="__main__": main()
