# Pruebas

## Prompt tests (HappyRobot)

Cada prueba define una conversación y el comportamiento esperado. Un juez LLM la califica. El *Full test gate* las corre todas antes de publicar en producción.

| # | Escenario | Agente | Qué valida |
|---|---|---|---|
| 1 | Cotización, escenario A | Outbound | Monterrey → CDMX con alimentos y $10 M: tasa de 0.10 % y $10,000 |
| 2 | Cotización, escenario B | Outbound | Ruta y mercancía de riesgo máximo: tasa topada en 0.50 % |
| 3 | Robo / siniestro | Sofía | Primero pregunta por el operador, da la línea 24 h y los documentos, y **no** llama herramientas antes de tiempo |
| 4 | Identifica cliente nuevo o existente | Sofía | Pregunta si ya es cliente después de conectar, y **no** usa herramientas |
| 5 | Negociación | Sofía | Ancla el valor contra la pérdida de un robo antes de ofrecer opciones |
| 6 | Tono amiguero (cliente cansado) | Sofía | Reacciona con empatía y una pregunta ligera antes del negocio |
| 7 | Llamada real "no sé" | Sofía | No cuelga, toma la iniciativa y la mención de la cotización cuenta como un plus |

El *test gate* de producción tenía 8 pruebas; aquí están las 7 principales del proyecto.

**Resultado final del gate en producción: 8 de 8 pruebas aprobadas.**

## Pruebas unitarias del cotizador

```bash
python3 -m unittest discover -s tests -v
```

Validan los escenarios A y B, los alias de ciudades ("CDMX", "mty"), la ruta invertida y que la tasa siempre quede entre 0.10 % y 0.50 %.
