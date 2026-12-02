# Arquitectura

El proyecto es un solo workflow de HappyRobot. Un número telefónico de la plataforma recibe las llamadas, y el workflow decide qué agente atiende según el número que llama.

## Disparador

- `hr.phone.inbound_to_number(...)`: llamada entrante al número de HappyRobot.
- Condición: si la llamada viene del número del demo, se dispara el **agente outbound** al CEO. Cualquier otro número lo atiende **Sofía**.

## Agente outbound: pitch al CEO

| Elemento | Detalle |
|---|---|
| Nodo | `hr.ai_agent.outbound` |
| Idiomas | Español / inglés |
| Mensaje inicial | Dato del 4 % de carga asegurada y la oportunidad de ~505 MDP en primas |
| Objetivo | Agendar una reunión o piloto, y completar la demo de cotización |

**Herramientas**
- `tool` (cotizar carga): `code.run_python_sandbox` con `cotizar_carga_code`.
- `enviar_cotizacion_ceo`: `outlook.send_email`, solo después de confirmar el correo letra por letra.
- `registrar_oportunidad`: `code.run_python_sandbox`, que guarda la ruta, la mercancía, los factores de riesgo, el costo, el correo y el interés en una reunión.

## Agente inbound: Sofía

| Elemento | Detalle |
|---|---|
| Nodo | `hr.ai_agent.inbound` |
| Voz | Femenina, español mexicano, multilenguaje |
| Contexto dinámico | `{time.now_america_mexico_city}`: fecha y hora actual, para agendar fechas reales |
| Fondo | Ambiente de call center |

**Herramientas**

| Herramienta | Nodo | Cuándo se usa |
|---|---|---|
| `cotizar_carga` | `code.run_python_sandbox` | Con ruta, valor y mercancía confirmados |
| `registrar_expediente` | `code.run_python_sandbox` | Al cerrar o al agendar, con datos reales de la operación |
| `send_email` (resumen) | `file.convert_to_file` + `outlook.send_email` | Cuando el cliente acepta recibir el resumen por correo |
| `agendar_seguimiento` | `code.run_python_sandbox` | Solo cuando el cliente aceptó un día y una hora concretos |

### Candado de fecha futura

`agendar_seguimiento` valida la fecha en código. Si la fecha no es un día futuro, responde `estado: rechazado` y Sofía tiene que pedir otra fecha al cliente. Así el modelo no puede registrar citas fantasma ni fechas pasadas aunque se equivoque:

```python
hoy = (datetime.now(timezone.utc) - timedelta(hours=6)).date()
if fecha_cita is None or fecha_cita <= hoy:
    return {'estado': 'rechazado', 'notas': 'NO SE AGENDO: la fecha debe ser un dia futuro...'}
```

## Flujo de despliegue

```mermaid
flowchart LR
    A[Branch personal] -->|commit| B[Commit]
    B -->|create_deployment| C{Checks}
    C -->|Workflow validation| D{Full test gate}
    D -->|8/8 tests OK| E[Publicado en produccion]
    D -->|falla| F[Cerrar deployment, corregir prompt o tests]
    F --> A
```
