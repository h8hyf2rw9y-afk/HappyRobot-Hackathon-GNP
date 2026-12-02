# Cómo se construyó

## 1. Preparación

- Conecté Claude con HappyRobot mediante **MCP**. Así pude leer, editar, probar y desplegar el workflow desde una conversación.
- Elegí el modo **Turbo**: el workflow completo se escribe como código Python con el DSL de HappyRobot, en lugar de arrastrar nodos.
- Para no afectar a mis compañeros, creé una **branch propia** (`emiliano-dev`) y fui jalando los commits nuevos del equipo.

## 2. Definir el negocio

- **Cliente objetivo:** asesores de una aseguradora que venden seguros de transporte (GNP Seguros), y transportistas y dueños de flotillas como usuarios finales.
- **Dos audiencias:** el **CEO**, con un pitch de oportunidad de negocio y una demo, y los **asesores**, para quienes Sofía adelanta el trabajo de prospección.
- **Principio de venta:** las personas compran por emociones y confianza, y los números solo confirman la decisión. Por eso Sofía traduce el dolor a dinero con las cifras del propio cliente.
- **Investigué** las objeciones típicas del sector ("está caro", "ya tengo agente", "las aseguradoras no pagan"…) y el producto de **Camiones, Tractos y Remolques**.

## 3. Construcción por etapas

1. **Prompt base de Sofía:** quién es, qué vende y cómo habla.
2. **Separar cliente nuevo y existente:** el cliente existente no pasa por el interrogatorio de prospecto.
3. **Herramientas:** cotizador, expediente para suscripción, resumen por correo y agenda.
4. **Cotización estimada en línea** dentro de la llamada de Sofía, con la misma lógica que la demo del CEO.
5. **Agente outbound:** limpié y adapté el prompt del pitch al CEO que había preparado el equipo.
6. **Prompt tests** para los escenarios críticos.

## 4. Colaboración en equipo

- Gabriel trabajaba en la misma branch que yo. Acordamos **hacer commit de cada cambio** para que los dos viéramos el trabajo del otro.
- Cuando hubo **conflictos** (ediciones al mismo tiempo, cambios de Gabriel sin commit), primero guardé sus cambios con un commit. Después comparé los commits y, cuando hizo falta, creé una branch limpia (`emiliano-sofia-amiguera`) desde su último commit, para no perder nada de su trabajo.
- Al final hice un **rebase** de mi branch sobre la versión desplegada para que el equipo quedara sincronizado.

## 5. Iteraciones con llamadas reales

Probé llamando al agente y revisé las transcripciones. Cada problema se convirtió en una corrección y en una prueba nueva:

| Problema detectado | Corrección |
|---|---|
| Sofía **colgaba** cuando el prospecto decía "no sé para qué llamé" | Sección "Tú llevas la venta": un "no sé" no es un no, y Sofía toma la iniciativa con un gancho y la cotización en línea |
| **Agendaba citas** que nadie pidió, con fechas equivocadas | "Regla crítica de herramientas" al inicio del prompt y **candado de fecha futura** en el código |
| Al negociar **no anclaba el valor** | Regla: en la primera respuesta a una objeción de precio, comparar siempre el costo del seguro con la pérdida de un solo robo |
| Tono **muy formal** y respuestas largas | Estilo "cercana y amiguera": tutea, pregunta "¿cómo estás?", muestra empatía y usa una o dos frases por turno |
| Usaba herramientas durante un **siniestro** | Primero lo humano y la línea de atención 24 h, y las herramientas solo después de tener los datos |

## 6. Despliegue

- Cada versión pasó por **Workflow validation** y por el **Full test gate**, que corre todas las prompt tests.
- Un deployment falló el gate (6 de 8 pruebas). Cerré ese deployment, corregí el prompt y las expectativas de las pruebas, y volví a desplegar con **8 de 8 pruebas aprobadas**.

## Aprendizajes

- **Las reglas importantes van en código, no solo en el prompt.** El candado de fecha futura evitó un error que el prompt solo no lograba frenar.
- **Probar con llamadas reales** encuentra problemas que ninguna prueba escrita anticipa.
- **Una branch por persona y commits frecuentes** evitan perder trabajo cuando varios editan el mismo workflow.
- **Para que un agente de voz suene natural** ayudan las frases cortas, una pregunta a la vez y reaccionar a lo que dijo la persona.
