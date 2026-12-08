"""Simulacion educativa de agentes inteligentes para conduccion Tesla.
No representa ni sustituye el sistema real de Tesla.
"""
import random
from Modelado_Tesla.mamdani import ControladorMamdani

class Carretera:
    DISTANCIA_SEGURA = 20
    DISTANCIA_PELIGRO = 8
    def __init__(self, pasos=60, semilla=7):
        self.azar = random.Random(semilla)
        self.pasos = pasos
        self.reiniciar()
    def reiniciar(self):
        self.t=0; self.distancia=30.0; self.velocidad=50.0
        self.obstaculo=False; self.carril_visible=True
        self.frenados=0; self.colisiones=0; self.penalizacion=0.0
        return self.percepcion()
    def percepcion(self):
        return {"t":self.t, "distancia":round(max(0,self.distancia+self.azar.uniform(-3,3)),1),
                "obstaculo":self.obstaculo,"carril_visible":self.carril_visible}
    def paso(self,frenar):
        self.obstaculo=self.azar.random()<0.10
        self.carril_visible=self.azar.random()>0.10
        if frenar:
            self.velocidad=max(0,self.velocidad-10); self.frenados+=1
        else: self.velocidad=min(80,self.velocidad+2)
        self.distancia += 5 if frenar else -self.velocidad*0.08
        self.distancia=max(0,min(50,self.distancia))
        if self.distancia<self.DISTANCIA_PELIGRO: self.penalizacion+=10
        if self.obstaculo and not frenar:
            self.colisiones+=1; self.penalizacion+=50
        self.t+=1
        return self.percepcion(), self.t>=self.pasos
    def desempeno(self): return self.penalizacion+self.frenados

class AgenteReactivo:
    """Decide usando unicamente la percepcion actual."""
    def actuar(self,p): return p["distancia"]<15 or p["obstaculo"]

class AgenteConModelo:
    """Recuerda la distancia anterior y usa inferencia difusa Mamdani."""
    def __init__(self):
        self.distancia_anterior=None
        self.controlador=ControladorMamdani()
        self.ultima_intensidad=0.0
    def actuar(self,p):
        distancia=p["distancia"]
        acercandose=(self.distancia_anterior is not None and distancia<self.distancia_anterior)
        self.distancia_anterior=distancia
        resultado=self.controlador.evaluar(distancia,p["obstaculo"],p["carril_visible"])
        self.ultima_intensidad=resultado["intensidad"]
        # La memoria refuerza la precaucion cuando la distancia disminuye y ya es corta.
        return resultado["frenar"] or (acercandose and distancia<20)

def correr(agente_clase,semilla,pasos=60):
    carretera=Carretera(pasos,semilla); percepcion=carretera.reiniciar()
    agente=agente_clase(); fin=False
    while not fin:
        frenar=agente.actuar(percepcion)
        percepcion,fin=carretera.paso(frenar)
    return carretera.desempeno(),carretera.colisiones,carretera.frenados

def comparar(pasos=60,repeticiones=20):
    print("SIMULACION DEL SISTEMA INTELIGENTE DE CONDUCCION TESLA")
    print("El agente basado en modelo incorpora inferencia difusa Mamdani.\n")
    print(f"{'Agente':20s} {'Puntuacion':>12s} {'Colisiones':>12s} {'Frenados':>10s}")
    print("-"*58)
    for nombre,clase in [("Reactivo",AgenteReactivo),("Modelo + Mamdani",AgenteConModelo)]:
        resultados=[correr(clase,s,pasos) for s in range(repeticiones)]
        n=len(resultados)
        print(f"{nombre:20s} {sum(r[0] for r in resultados)/n:12.1f} "
              f"{sum(r[1] for r in resultados)/n:12.2f} {sum(r[2] for r in resultados)/n:10.2f}")

if __name__=="__main__": comparar()
