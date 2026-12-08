# Sistema Inteligente de Conducción Tesla

## 1. Descripción del proyecto

Este proyecto consiste en el desarrollo de una simulación académica de un sistema inteligente de conducción inspirado en Tesla. Su propósito es representar cómo un vehículo puede percibir su entorno, analizar situaciones de riesgo y tomar decisiones para mejorar la seguridad durante la conducción.

El sistema está desarrollado en Python e incorpora agentes inteligentes, conjuntos difusos y un modelo de inferencia Mamdani.

## 2. Objetivo

Desarrollar y comparar agentes inteligentes capaces de tomar decisiones durante una simulación de conducción, considerando la distancia de seguridad, la presencia de obstáculos y la visibilidad del carril.

## 3. Modelo PEAS

**P – Medida de desempeño:** minimizar colisiones y situaciones peligrosas, mantener una distancia segura y evitar frenados innecesarios. En el programa se mide mediante penalizaciones, número de colisiones y número de frenados.

**E – Entorno:** carretera simulada con distancia respecto a otro vehículo, presencia de obstáculos y visibilidad del carril. El contexto general contempla vehículos, peatones, señales y condiciones climáticas, aunque no todos están implementados en el código.

**A – Actuadores:** frenos y control de aceleración/velocidad. La dirección se menciona en el contexto general, pero no está simulada en el programa actual.

**S – Sensores:** cámaras simuladas mediante los datos de distancia, presencia de obstáculos y visibilidad del carril. No se conecta una cámara física ni un sensor real.

**Relación con el código:** `Carretera.percepcion()` entrega las observaciones; `AgenteReactivo` y `AgenteConModelo` toman decisiones; `Carretera.paso()` simula la acción de frenar o continuar acelerando.

## 4. Agentes inteligentes

- **Agente reactivo simple:** toma decisiones a partir de las percepciones actuales.
- **Agente basado en modelo:** utiliza información anterior para analizar los cambios del entorno y decidir cuándo frenar.

## 5. Conjuntos difusos

Se utilizan funciones de pertenencia para representar diferentes niveles de distancia:

- Distancia baja.
- Distancia media.
- Distancia alta.

Se implementan las funciones triangular, trapezoidal y gaussiana.

## 6. Operaciones difusas

El proyecto demuestra las operaciones de unión, intersección, complemento y diferencia entre conjuntos difusos.

## 7. Modelo Mamdani

Se incorpora un modelo de inferencia difusa Mamdani para determinar la intensidad de frenado considerando la distancia, la presencia de obstáculos y la visibilidad del carril.

## 8. Datos y pruebas

Los escenarios de prueba se encuentran en `pruebas/datos_prueba.json`. Las pruebas automáticas se ejecutan mediante `pruebas/probar_sistema.py`.

## 9. Estructura del proyecto

- `tesla.py`: simulación y comparación de agentes.
- `Conjuntos_Difusos/`: operaciones entre conjuntos.
- `Docs/`: documentación del proyecto.
- `Modelado_Tesla/`: funciones de pertenencia, conjuntos y modelo Mamdani.
- `pruebas/`: datos y pruebas automáticas.
- `evidencias/`: gráficas generadas.
- `requirements.txt`: bibliotecas necesarias.

## 10. Instalación y ejecución

Instalar las dependencias:

```bash
python3 -m pip install -r requirements.txt
```

Ejecutar la simulación:

```bash
python3 tesla.py
```

Ejecutar el modelado:

```bash
python3 Modelado_Tesla/main.py
```

Generar las gráficas:

```bash
python3 Modelado_Tesla/graficas.py
```

Ejecutar las operaciones difusas:

```bash
python3 Conjuntos_Difusos/conjuntos_difusos.py
```

Ejecutar las pruebas:

```bash
python3 pruebas/probar_sistema.py
```

## 11. Conclusión

El desarrollo de este proyecto permitió comprender cómo funcionan los agentes inteligentes y cómo pueden aplicarse en una simulación de conducción autónoma. Mediante Python, las funciones de pertenencia, las operaciones difusas y el modelo Mamdani, se logró representar la toma de decisiones ante diferentes situaciones de riesgo.

## 12. Nota

Este proyecto es una simulación académica simplificada. No representa el software real de Tesla ni es un sistema apto para conducir vehículos reales.
