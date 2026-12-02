# HappyRobot Hackathon — Agentes de voz con IA para GNP Seguros

> **Hackathon HappyRobot · Monterrey · noviembre 2026 · Equipo 1**
> Emiliano González · Gabriel · Ignacio

Dos agentes de voz con IA, construidos en la plataforma [HappyRobot](https://www.happyrobot.ai), para ayudar a una aseguradora (caso: **GNP Seguros**) a vender **seguros de transporte de carga**:

| Agente | Tipo | Qué hace |
|---|---|---|
| **Sofía** | Inbound (recibe llamadas) | Atiende a transportistas, detecta si son clientes nuevos o existentes, entiende su operación, convierte su dolor en dinero, **cotiza en línea**, negocia, cierra en la llamada o agenda el seguimiento. |
| **Outbound CEO** | Outbound (hace la llamada) | Llama al CEO de la aseguradora, presenta la oportunidad de negocio y hace una **demo de cotización en vivo**. Le envía la cotización por correo y registra la oportunidad. |

---

## El problema

- Se estima que **solo ~4 % de la carga terrestre en México está asegurada**. Para el pitch se calculó que un punto porcentual más equivaldría a **~505 millones de pesos en primas nuevas**. *Son estimaciones del pitch, no estadísticas oficiales.*
- Los asesores pierden tiempo en prospección, en preguntas repetidas y en cotizaciones manuales.
- Los transportistas desconfían de las aseguradoras. Compran por **confianza y emociones** (tranquilidad, sentirse escuchados), no por una lista de coberturas.

## La solución

Agentes de voz que **adelantan el trabajo del asesor**. Contestan 24/7, hacen el descubrimiento con los datos que necesita el área de suscripción, dan una cotización estimada en la misma llamada y dejan el expediente listo para que el asesor solo cierre.

```mermaid
flowchart TD
    A[Llamada entrante al numero de HappyRobot] --> B{Quien llama?}
    B -- Numero del demo --> C[Agente Outbound CEO]
    C --> C1[Pitch: oportunidad del 4%]
    C1 --> C2[Herramienta: cotizar_carga]
    C2 --> C3[Herramienta: enviar_cotizacion_ceo por correo]
    C3 --> C4[Herramienta: registrar_oportunidad]
    B -- Cualquier otro numero --> D[Sofia - Agente Inbound]
    D --> E{Cliente nuevo o existente?}
    E -- Nuevo --> F[Descubrimiento: unidades, carga, rutas, seguridad, siniestralidad]
    F --> G[Del problema al dinero]
    G --> H[Herramienta: cotizar_carga - cotizacion estimada en linea]
    H --> I[Propuesta + negociacion + objeciones]
    E -- Existente --> J[Siniestro / renovacion / ampliar / queja]
    I --> K{Cierra hoy?}
    J --> K
    K -- Si --> L[Herramienta: registrar_expediente + enviar resumen por correo]
    K -- No --> M[Herramienta: agendar_seguimiento con fecha futura]
```

## Cómo funciona Sofía (agente inbound)

1. **Apertura y confianza.** Saluda como amiga ("¿Cómo estás?"), reacciona a cómo se siente la persona y solo después habla de negocio.
2. **Identifica si es cliente nuevo o existente**, y con eso elige una de dos rutas.
3. **Ruta A, cliente nuevo:**
   - **Descubrimiento conversado:** unidades, tipo de carga, rutas, valor, GPS y custodia, seguro actual y siniestros. Son los datos que pide suscripción.
   - **Del problema al dinero:** "Si mañana le roban una unidad con carga, ¿cuánto vale esa carga?". El cliente pone la cifra.
   - **Cotización estimada en línea:** pide ruta, valor y mercancía, y usa la herramienta `cotizar_carga`.
   - **Negociación:** primero ancla el valor ("5 mil por viaje contra 2 millones de un robo"), luego da opciones y trabaja con su presupuesto. Nunca inventa descuentos.
   - **Objeciones:** "está caro", "ya tengo seguro", "las aseguradoras no pagan", "mándame información", "lo tengo que pensar"…
   - **Cierra en la llamada** o **agenda** con día y hora concretos.
4. **Ruta B, cliente existente:** siniestro (primero lo humano y la línea de atención 24 h), renovación, ampliación o queja.
5. Es **bilingüe** (español e inglés) y tiene **reglas de seguridad**: no inventa precios, coberturas ni pólizas, y la cotización siempre es ilustrativa.

Prompt completo: [`docs/prompts/sofia-inbound.md`](docs/prompts/sofia-inbound.md)

## Cotizador de carga

Fórmula ilustrativa que se usa como herramienta de los dos agentes (código en [`src/cotizador.py`](src/cotizador.py)):

```
tasa  = 0.10% + 0.05% x (puntos de riesgo de ruta + de mercancía arriba de 1)   ->  acotada entre 0.10% y 0.50%
costo = valor asegurado x tasa
```

| Escenario | Ruta | Mercancía | Valor | Tasa | Costo |
|---|---|---|---|---|---|
| A | Monterrey → CDMX (riesgo 1) | Alimentos (1) | $10,000,000 MXN | 0.10 % | $10,000 MXN |
| B | Puebla → Veracruz (riesgo 5) | Electrónicos (5) | $1,000,000 MXN | 0.50 % | $5,000 MXN |

```bash
python3 -m unittest discover -s tests -v   # corre las pruebas del cotizador
python3 src/cotizador.py                   # ejemplos
```

## Stack

- **HappyRobot** con agentes de voz inbound y outbound, en modo *Turbo*: el workflow se define en Python con su DSL (`hr.*`).
- **Modelo LLM:** `gpt-6-luna` dentro de HappyRobot.
- **Voz:** voz femenina en español mexicano, multilenguaje español/inglés.
- **Herramientas:** nodos `code.run_python_sandbox` (cotizador, expediente, agenda con candado de fecha futura) y `outlook.send_email` (resúmenes y cotizaciones).
- **Control de versiones dentro de HappyRobot:** branches, commits, rebases, deployments a producción con *Workflow validation* y *Full test gate*.
- **Pruebas:** *prompt tests* evaluadas por un juez LLM.
- **Asistencia de IA:** usé Claude (Anthropic) conectado a HappyRobot por MCP para escribir, probar y desplegar el workflow.

## Estructura del repositorio

```
.
├── README.md                       <- este documento
├── workflow/
│   └── gnp_seguros_workflow.py     <- workflow exportado de HappyRobot (sanitizado)
├── src/
│   └── cotizador.py                <- logica del cotizador de carga
├── tests/
│   └── test_cotizador.py           <- pruebas unitarias del cotizador
└── docs/
    ├── arquitectura.md             <- nodos, herramientas y flujo de datos
    ├── proceso-de-construccion.md  <- como se construyo, iteraciones y aprendizajes
    ├── pruebas.md                  <- escenarios de prompt tests y resultados
    ├── evidencia/                  <- fotos y capturas del hackathon
    └── prompts/
        ├── sofia-inbound.md
        └── outbound-ceo.md
```

## Mi participación (Emiliano González)

- Diseñé y construí el **agente inbound Sofía**: la estrategia de venta emocional, las rutas de cliente nuevo y existente, la negociación, el manejo de objeciones, el cierre y la agenda.
- Integré la **cotización estimada en línea** en Sofía y limpié y adapté el **prompt del agente outbound** del pitch al CEO.
- Implementé las **herramientas** del workflow: cotizador, expediente para suscripción, resumen por correo y agenda con validación de fecha futura.
- Creé las **prompt tests** y usé el *Full test gate* para que nada llegara a producción sin pasar las pruebas.
- Trabajé en **branches propias** (`emiliano-dev`, `emiliano-sofia-amiguera`), resolví conflictos con los cambios de mi compañero y desplegué a producción.
- **Iteré con llamadas reales:** corregí que Sofía colgara ante un "no sé", que agendara citas sin que el cliente las aceptara y que no anclara el valor al negociar. También la hice más cercana y "amiguera".

Detalle completo en [`docs/proceso-de-construccion.md`](docs/proceso-de-construccion.md).

## Aviso

Proyecto demostrativo hecho en un hackathon. **No es un producto oficial de GNP Seguros ni de HappyRobot.** Las cotizaciones son ilustrativas y no son ofertas vinculantes ni pólizas. Retiré del código los números telefónicos, las credenciales, los correos y las conversaciones reales.
