# PEAS – Sistema inteligente de conducción Tesla (simulación académica)

**P – Medida de desempeño:** minimizar colisiones y situaciones peligrosas, mantener una distancia segura y evitar frenados innecesarios. En el programa se mide mediante penalizaciones, número de colisiones y número de frenados.

**E – Entorno:** carretera simulada con distancia respecto a otro vehículo, presencia de obstáculos y visibilidad del carril. El contexto general contempla vehículos, peatones, señales y condiciones climáticas, aunque no todos están implementados en el código.

**A – Actuadores:** frenos y control de aceleración/velocidad. La dirección se menciona en el contexto general, pero no está simulada en el programa actual.

**S – Sensores:** cámaras simuladas mediante los datos de distancia, presencia de obstáculos y visibilidad del carril. No se conecta una cámara física ni un sensor real.

**Relación con el código:** `Carretera.percepcion()` entrega las observaciones; `AgenteReactivo` y `AgenteConModelo` toman decisiones; `Carretera.paso()` simula la acción de frenar o continuar acelerando.
