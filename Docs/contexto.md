# Contexto del sistema inteligente Tesla

1. **Funcionalidad:** simula la detección de distancia, obstáculos y visibilidad del carril para decidir si el vehículo debe frenar.
2. **Objetivo:** comparar un agente reactivo simple con un agente basado en modelo que incorpora inferencia difusa Mamdani.
3. **Fuentes de datos:** datos simulados de distancia, obstáculo y visibilidad del carril. No se utilizan cámaras físicas.
4. **Procesamiento:** el agente basado en modelo recuerda la distancia anterior y el controlador Mamdani calcula el grado de frenado a partir de conjuntos difusos.
5. **Toma de decisiones:** aplica reglas difusas para determinar si corresponde no frenar, frenar moderadamente o frenar fuertemente.
6. **Actuación:** la simulación modifica la velocidad y la distancia cuando el agente decide frenar o continuar.
7. **Entorno:** carretera simulada con distancia de seguridad en un universo de 0 a 50 metros, obstáculos y visibilidad del carril.
8. **Limitaciones:** no representa el sistema comercial real de Tesla; no procesa video, peatones, señales ni clima de forma directa. Los resultados dependen de los parámetros y escenarios simulados.
9. **Supervisión humana:** el programa es una práctica académica y no debe utilizarse para controlar un vehículo real.
10. **Adaptación:** el agente basado en modelo conserva la distancia anterior y utiliza las reglas difusas para ajustar su decisión.
