# Architecture

The project is a single HappyRobot workflow. A HappyRobot phone number receives calls, and the workflow decides which agent handles each call based on the caller's number.

## Trigger

- `hr.phone.inbound_to_number(...)`: an incoming call to the HappyRobot number.
- Condition: if the call comes from the demo number, the workflow launches the **outbound agent** to the CEO. Any other caller is handled by **Sofía**.

## Outbound agent: CEO pitch

| Item | Detail |
|---|---|
| Node | `hr.ai_agent.outbound` |
| Languages | Spanish / English |
| Opening line | The 4% insured-freight data point and the ~MXN 505M premium opportunity |
| Goal | Book a meeting or pilot, and complete the live quote demo |

**Tools**
- `tool` (quote cargo): `code.run_python_sandbox` running `cotizar_carga_code`.
- `enviar_cotizacion_ceo`: `outlook.send_email`, used only after confirming the email address letter by letter.
- `registrar_oportunidad`: `code.run_python_sandbox`, which logs the route, cargo, risk factors, cost, email, and meeting interest.

## Inbound agent: Sofía

| Item | Detail |
|---|---|
| Node | `hr.ai_agent.inbound` |
| Voice | Female, Mexican Spanish, multilingual |
| Dynamic context | `{time.now_america_mexico_city}`: current date and time, so she schedules real dates |
| Background audio | Call-center ambience |

**Tools**

| Tool | Node | When it is used |
|---|---|---|
| `cotizar_carga` | `code.run_python_sandbox` | Once route, value, and cargo type are confirmed |
| `registrar_expediente` | `code.run_python_sandbox` | When closing or scheduling, with real data about the operation |
| `send_email` (summary) | `file.convert_to_file` + `outlook.send_email` | When the customer agrees to receive the summary by email |
| `agendar_seguimiento` | `code.run_python_sandbox` | Only after the customer accepts a concrete day and time |

### Future-date guard

`agendar_seguimiento` validates the date in code. If the date is not a future day, it returns `estado: rechazado` (rejected), and Sofía has to ask the customer for another date. This way the model cannot log phantom appointments or past dates, even if it makes a mistake:

```python
hoy = (datetime.now(timezone.utc) - timedelta(hours=6)).date()   # today in Mexico
if fecha_cita is None or fecha_cita <= hoy:
    return {'estado': 'rechazado', 'notas': 'NOT SCHEDULED: the date must be a future day...'}
```

## Deployment flow

```mermaid
flowchart LR
    A[Personal branch] -->|commit| B[Commit]
    B -->|create_deployment| C{Checks}
    C -->|Workflow validation| D{Full test gate}
    D -->|8/8 tests pass| E[Published to production]
    D -->|fails| F[Close deployment, fix prompt or tests]
    F --> A
```
