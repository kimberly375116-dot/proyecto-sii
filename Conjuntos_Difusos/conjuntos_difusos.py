"""Operaciones basicas entre conjuntos difusos."""
import numpy as np
def _validar(a,b=None):
    aa=np.asarray(a,dtype=float)
    if np.any((aa<0)|(aa>1)): raise ValueError("Las pertenencias deben estar entre 0 y 1")
    if b is None: return aa
    bb=np.asarray(b,dtype=float)
    if np.any((bb<0)|(bb>1)): raise ValueError("Las pertenencias deben estar entre 0 y 1")
    if aa.shape!=bb.shape: raise ValueError("Los conjuntos A y B deben tener la misma forma")
    return aa,bb
def union_max(a,b):
    aa,bb=_validar(a,b); return np.maximum(aa,bb)
def interseccion_min(a,b):
    aa,bb=_validar(a,b); return np.minimum(aa,bb)
def complemento(a):
    return 1-_validar(a)
def diferencia(a,b):
    aa,bb=_validar(a,b); return np.minimum(aa,1-bb)
if __name__=="__main__":
    A=np.array([.20,.70,1.00,.40]); B=np.array([.60,.50,.30,0.00])
    print("A:",A); print("B:",B)
    print("Union maximo:",union_max(A,B))
    print("Interseccion minimo:",interseccion_min(A,B))
    print("Complemento A:",complemento(A))
    print("Complemento B:",complemento(B))
    print("Diferencia A-B:",diferencia(A,B))
