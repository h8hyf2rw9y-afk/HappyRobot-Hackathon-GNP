# HappyRobot workflow (Turbo / Python DSL) - GNP Seguros hackathon project
# Exported from the HappyRobot platform and SANITIZED for publication:
#   - Phone numbers replaced with +1XXXXXXXXXX / +52XXXXXXXXXX / +52YYYYYYYYYY
#   - Credential IDs and names replaced with <CREDENCIAL_...> placeholders
# This file is documentation/evidence: it does not run outside HappyRobot.
# Prompts and tool descriptions are in Spanish because the agents speak Spanish.

from typing import Any
from happyrobot import workflow as hr

class SendOutlookEmailCeoHeaders(hr.Schema):
    bcc: list[Any] | None = None
    cc: list[Any] | None = None
    reply_to: list[Any] | None = None
    subject: str | None = None
    to: str | None = None
    __annotations__ = {**locals().get("__annotations__", {}), "from": str | None}

class SendOutlookEmailCeoOutput(hr.Schema):
    error: bool | None = None
    headers: SendOutlookEmailCeoHeaders | None = None
    message: str | None = None

class SendOutlookEmailHeaders(hr.Schema):
    bcc: list[Any] | None = None
    cc: list[Any] | None = None
    reply_to: str | None = None
    subject: str | None = None
    to: str | None = None
    __annotations__ = {**locals().get("__annotations__", {}), "from": str | None}

class SendOutlookEmailOutput(hr.Schema):
    headers: SendOutlookEmailHeaders | None = None
    id: str | None = None
    labelIds: list[str] | None = None
    threadId: str | None = None

class SeguimientoOutput(hr.Schema):
    empresa: str | None = None
    estado: str | None = None
    fecha: str | None = None
    hora: str | None = None
    nombre: str | None = None
    notas: str | None = None
    telefono: str | None = None

class ReceiveIncomingCallInput(hr.Schema):
    from_number: str | None = None
    raw_headers: str | None = None
    room_name: str | None = None
    to_number: str | None = None
    user_to_user: str | None = None

class OportunidadOutput(hr.Schema):
    company: str | None = None
    contact_email: str | None = None
    contact_name: str | None = None
    costo_estimado: str | None = None
    demo_completed: bool | None = None
    destino: str | None = None
    factor_riesgo_mercancia: str | None = None
    factor_riesgo_ruta: str | None = None
    follow_up_required: bool | None = None
    meeting_interest: str | None = None
    mercancia: str | None = None
    moneda: str | None = None
    origen: str | None = None
    tasa_prima: str | None = None
    valor: str | None = None

class InitiateCustomerCallAgentVoiceClonedLanguageAccentsItem(hr.Schema):
    accent_key: str | None = None
    accent_label: str | None = None
    language: str | None = None
    locale: str | None = None

class InitiateCustomerCallAgentVoice(hr.Schema):
    cloned_language_accents: list[InitiateCustomerCallAgentVoiceClonedLanguageAccentsItem] | None = None
    id: str | None = None
    language: str | None = None
    name: str | None = None

class InitiateCustomerCallAgentVoicesItemClonedLanguageAccentsItem(hr.Schema):
    accent_key: str | None = None
    accent_label: str | None = None
    language: str | None = None
    locale: str | None = None

class InitiateCustomerCallAgentVoicesItem(hr.Schema):
    cloned_language_accents: list[InitiateCustomerCallAgentVoicesItemClonedLanguageAccentsItem] | None = None
    id: str | None = None
    language: str | None = None
    name: str | None = None

class InitiateCustomerCallAgent(hr.Schema):
    language_accents: list[str] | None = None
    languages: list[str] | None = None
    name: str | None = None
    voice: InitiateCustomerCallAgentVoice | None = None
    voices: list[InitiateCustomerCallAgentVoicesItem] | None = None

class InitiateCustomerCallNow(hr.Schema):
    day: int | None = None
    friendly: str | None = None
    iso: str | None = None
    month: int | None = None
    ts: int | None = None
    year: int | None = None

class InitiateCustomerCallOutput(hr.Schema):
    agent: InitiateCustomerCallAgent | None = None
    assistant_cut_message_ratio: int | None = None
    assistant_messages_per_turn_avg: int | None = None
    background: str | None = None
    broker_app_load_id: str | None = None
    call_end_event: str | None = None
    call_end_initiator: str | None = None
    caller_audio_received: bool | None = None
    contact_id: str | None = None
    contact_intel_blocked: bool | None = None
    contact_intelligence_collection_enabled: bool | None = None
    disable_hangup: bool | None = None
    disable_keypress_transcription: bool | None = None
    disable_stay_silent_filler: bool | None = None
    disable_time_fillers: bool | None = None
    duration: int | None = None
    enable_denoised_stt: bool | None = None
    error: str | None = None
    fail_run_on_sip_error: bool | None = None
    failure_reason: str | None = None
    is_external_account: bool | None = None
    is_retry: bool | None = None
    keyterms: str | None = None
    keyterms_drop_reason: str | None = None
    keyterms_dropped: list[Any] | None = None
    keyterms_dropped_count: int | None = None
    max_call_duration: int | None = None
    max_duration_transfer_number: str | None = None
    messages_per_turn_avg: int | None = None
    multi_lingual: bool | None = None
    navigate_phone_trees: bool | None = None
    now: InitiateCustomerCallNow | None = None
    num_assistant_cut_messages: int | None = None
    num_assistant_turns: int | None = None
    num_tool_calls: int | None = None
    num_total_turns: int | None = None
    num_user_filler_messages: int | None = None
    num_user_turns: int | None = None
    number: str | None = None
    number_classification: str | None = None
    numerals: bool | None = None
    out_of_business_hours_blocked: bool | None = None
    p70_latency_ms: int | None = None
    p90_latency_ms: int | None = None
    phone_tree_prompt: str | None = None
    play_recording_message: bool | None = None
    real_time_classifiers: Any | None = None
    real_time_sentiment_classifier: bool | None = None
    reason_code: str | None = None
    record: bool | None = None
    redact: Any | None = None
    retry_attempt: int | None = None
    room_name: str | None = None
    sentiment: str | None = None
    session_id: str | None = None
    sip_code: int | None = None
    sip_status: str | None = None
    status: str | None = None
    stay_silent: bool | None = None
    to: str | None = None
    to_extension: str | None = None
    tools_result: list[Any] | None = None
    transcriber: str | None = None
    transcriber_tier: str | None = None
    transcript: str | None = None
    transcription_context: str | None = None
    user_filler_message_ratio: int | None = None
    user_messages_per_turn_avg: int | None = None
    verified_caller_id: str | None = None
    voice_mail: str | None = None
    voice_mail_prompt: str | None = None
    voice_notices: list[Any] | None = None

class InboundVoiceAgentAgentVoiceClonedLanguageAccentsItem(hr.Schema):
    accent_key: str | None = None
    accent_label: str | None = None
    language: str | None = None
    locale: str | None = None

class InboundVoiceAgentAgentVoice(hr.Schema):
    cloned_language_accents: list[InboundVoiceAgentAgentVoiceClonedLanguageAccentsItem] | None = None
    id: str | None = None
    language: str | None = None
    name: str | None = None

class InboundVoiceAgentAgentVoicesItemClonedLanguageAccentsItem(hr.Schema):
    accent_key: str | None = None
    accent_label: str | None = None
    language: str | None = None
    locale: str | None = None

class InboundVoiceAgentAgentVoicesItem(hr.Schema):
    cloned_language_accents: list[InboundVoiceAgentAgentVoicesItemClonedLanguageAccentsItem] | None = None
    id: str | None = None
    language: str | None = None
    name: str | None = None

class InboundVoiceAgentAgent(hr.Schema):
    languages: list[str] | None = None
    name: str | None = None
    voice: InboundVoiceAgentAgentVoice | None = None
    voices: list[InboundVoiceAgentAgentVoicesItem] | None = None

class InboundVoiceAgentNow(hr.Schema):
    day: int | None = None
    friendly: str | None = None
    iso: str | None = None
    month: int | None = None
    ts: int | None = None
    year: int | None = None

class InboundVoiceAgentOutput(hr.Schema):
    agent: InboundVoiceAgentAgent | None = None
    assistant_cut_message_ratio: int | None = None
    assistant_messages_per_turn_avg: int | None = None
    background: str | None = None
    call_end_event: str | None = None
    call_end_initiator: str | None = None
    caller_audio_received: bool | None = None
    contact_id: str | None = None
    contact_intelligence_collection_enabled: bool | None = None
    disable_hangup: bool | None = None
    disable_keypress_transcription: bool | None = None
    disable_stay_silent_filler: bool | None = None
    disable_time_fillers: bool | None = None
    duration: int | None = None
    enable_denoised_stt: bool | None = None
    enable_ring_cxiva: bool | None = None
    failure_reason: str | None = None
    is_external_account: bool | None = None
    keyterms: str | None = None
    keyterms_drop_reason: str | None = None
    keyterms_dropped: list[Any] | None = None
    keyterms_dropped_count: int | None = None
    max_call_duration: int | None = None
    max_duration_transfer_number: str | None = None
    messages_per_turn_avg: int | None = None
    multi_lingual: bool | None = None
    navigate_phone_trees: bool | None = None
    now: InboundVoiceAgentNow | None = None
    num_assistant_cut_messages: int | None = None
    num_assistant_turns: int | None = None
    num_tool_calls: int | None = None
    num_total_turns: int | None = None
    num_user_filler_messages: int | None = None
    num_user_turns: int | None = None
    number: str | None = None
    numerals: bool | None = None
    out_of_business_hours_blocked: bool | None = None
    p70_latency_ms: int | None = None
    p90_latency_ms: int | None = None
    phone_tree_prompt: str | None = None
    play_recording_message: bool | None = None
    real_time_classifiers: Any | None = None
    real_time_sentiment_classifier: bool | None = None
    record: bool | None = None
    redact: Any | None = None
    room_name: str | None = None
    sentiment: str | None = None
    session_id: str | None = None
    sip_code: int | None = None
    sip_status: str | None = None
    status: str | None = None
    stay_silent: bool | None = None
    tools_result: list[Any] | None = None
    transcriber: str | None = None
    transcriber_tier: str | None = None
    transcript: str | None = None
    transcription_context: str | None = None
    user_filler_message_ratio: int | None = None
    user_messages_per_turn_avg: int | None = None
    voice_notices: list[Any] | None = None
    __annotations__ = {**locals().get("__annotations__", {}), "from": str | None}

class ExpedienteOutput(hr.Schema):
    carga_y_rutas: str | None = None
    correo: str | None = None
    dolor_principal: str | None = None
    empresa: str | None = None
    estado: str | None = None
    nombre: str | None = None
    resultado: str | None = None
    seguro_y_siniestralidad: str | None = None
    telefono: str | None = None
    unidades: str | None = None
    valor_y_seguridad: str | None = None

class CotizacionCeoOutput(hr.Schema):
    aviso: str | None = None
    costo_estimado: str | None = None
    destino: str | None = None
    factor_riesgo_mercancia: int | None = None
    factor_riesgo_ruta: int | None = None
    mercancia: str | None = None
    moneda: str | None = None
    nivel_riesgo_mercancia: str | None = None
    nivel_riesgo_ruta: str | None = None
    origen: str | None = None
    tasa_prima: str | None = None
    valor_asegurado: str | None = None

class CotizacionOutput(hr.Schema):
    aviso: str | None = None
    costo_estimado: str | None = None
    destino: str | None = None
    factor_riesgo_mercancia: int | None = None
    factor_riesgo_ruta: int | None = None
    mercancia: str | None = None
    moneda: str | None = None
    nivel_riesgo_mercancia: str | None = None
    nivel_riesgo_ruta: str | None = None
    origen: str | None = None
    tasa_prima: str | None = None
    valor_asegurado: str | None = None

class ConvertToFileOutput(hr.Schema):
    artifact_id: str | None = None
    content_type: str | None = None
    file_name: str | None = None
    mime_type: str | None = None
    s3_uri: str | None = None
    size_bytes: int | None = None

def registrar_oportunidad_code(origen, destino, factor_riesgo_ruta, mercancia, factor_riesgo_mercancia, valor, moneda, tasa_prima, costo_estimado, contact_email, demo_completed, meeting_interest):
    return {'company': 'GNP', 'contact_name': 'Ignacio', 'origen': origen, 'destino': destino, 'factor_riesgo_ruta': factor_riesgo_ruta, 'mercancia': mercancia, 'factor_riesgo_mercancia': factor_riesgo_mercancia, 'valor': valor, 'moneda': moneda, 'tasa_prima': tasa_prima, 'costo_estimado': costo_estimado, 'contact_email': contact_email, 'demo_completed': bool(demo_completed), 'meeting_interest': meeting_interest, 'follow_up_required': True}

def cotizar_carga_code(origen, destino, valor, moneda, mercancia):
    import random
    import unicodedata

    def norm(texto):
        texto = str(texto or '').lower().strip()
        return ''.join((c for c in unicodedata.normalize('NFD', texto) if unicodedata.category(c) != 'Mn'))
    alias = {'cdmx': 'ciudad de mexico', 'df': 'ciudad de mexico', 'mexico': 'ciudad de mexico', 'mty': 'monterrey'}
    o = alias.get(norm(origen), norm(origen))
    d = alias.get(norm(destino), norm(destino))
    rutas = {('monterrey', 'ciudad de mexico'): 1, ('puebla', 'veracruz'): 5}
    factor_ruta = rutas.get((o, d)) or rutas.get((d, o)) or random.randint(1, 5)
    m = norm(mercancia)
    tabla = [(['papel', 'material'], 1), (['aliment', 'abarrot', 'comida', 'bebida'], 1), (['textil', 'ropa'], 2), (['industrial', 'componente', 'refacc', 'autoparte', 'maquinaria'], 3), (['farmac', 'medic'], 4), (['quimic'], 4), (['electron', 'celular', 'computad', 'tecnolog'], 5)]
    factor_mercancia = None
    for (claves, factor) in tabla:
        if any((clave in m for clave in claves)):
            factor_mercancia = factor
            break
    if factor_mercancia is None:
        factor_mercancia = random.randint(1, 5)
    valor_num = float(str(valor).replace(',', '').replace('$', '').strip())
    tasa_pct = 0.1 + (factor_ruta - 1 + (factor_mercancia - 1)) * 0.05
    tasa_pct = max(0.1, min(0.5, tasa_pct))
    costo = round(valor_num * tasa_pct / 100, 2)
    niveles = {1: 'Muy bajo', 2: 'Bajo', 3: 'Medio', 4: 'Alto', 5: 'Muy alto'}
    moneda_txt = str(moneda or 'MXN').upper()
    return {'origen': str(origen), 'destino': str(destino), 'factor_riesgo_ruta': factor_ruta, 'nivel_riesgo_ruta': niveles[factor_ruta], 'mercancia': str(mercancia), 'factor_riesgo_mercancia': factor_mercancia, 'nivel_riesgo_mercancia': niveles[factor_mercancia], 'valor_asegurado': '{:,.2f} {}'.format(valor_num, moneda_txt), 'moneda': moneda_txt, 'tasa_prima': '{:.2f}%'.format(tasa_pct), 'costo_estimado': '{:,.2f} {}'.format(costo, moneda_txt), 'aviso': 'Cotizacion estimada e ilustrativa; el precio final lo confirma el asesor y suscripcion de GNP.'}

def registrar_expediente_code(nombre, empresa, telefono, telefono_llamada, correo, unidades, carga_y_rutas, valor_y_seguridad, seguro_y_siniestralidad, dolor_principal, resultado):
    return {'estado': 'listo_para_suscripcion', 'nombre': nombre, 'empresa': empresa, 'telefono': telefono or telefono_llamada, 'correo': correo, 'unidades': unidades, 'carga_y_rutas': carga_y_rutas, 'valor_y_seguridad': valor_y_seguridad, 'seguro_y_siniestralidad': seguro_y_siniestralidad, 'dolor_principal': dolor_principal, 'resultado': resultado}

def registrar_seguimiento_code(nombre, empresa, fecha, hora, telefono, telefono_llamada, notas):
    from datetime import datetime, timedelta, timezone
    hoy = (datetime.now(timezone.utc) - timedelta(hours=6)).date()
    try:
        fecha_cita = datetime.strptime(str(fecha).strip(), '%Y-%m-%d').date()
    except Exception:
        fecha_cita = None
    if fecha_cita is None or fecha_cita <= hoy:
        return {'estado': 'rechazado', 'nombre': nombre, 'empresa': empresa, 'fecha': fecha, 'hora': hora, 'telefono': telefono or telefono_llamada, 'notas': 'NO SE AGENDO: la fecha debe ser un dia futuro que el cliente haya aceptado. Hoy es ' + hoy.isoformat() + '. Confirma con el cliente dia y hora antes de volver a intentarlo.'}
    return {'estado': 'agendado', 'nombre': nombre, 'empresa': empresa, 'fecha': fecha, 'hora': hora, 'telefono': telefono or telefono_llamada, 'notas': notas}

@hr.workflow(trigger=hr.phone.inbound_to_number(numbers=[{"id": "<ID_NUMERO_TELEFONICO>", "name": "Onboarding Number", "type": "telnyx", "number": "+1XXXXXXXXXX"}], require_webcall_auth=True, open_runs_page_on_trigger=True))
def receive_incoming_call(ctx, payload: ReceiveIncomingCallInput):
    if payload.from_number == "+52XXXXXXXXXX":
        initiate_customer_call: InitiateCustomerCallOutput = hr.ai_agent.outbound(agent_name="David", voices=[hr.ref("mmfzq31t9sx0", "Daniela HR")], languages=[hr.ref("es", "Spanish"), hr.ref("en", "English")], language_accents=[hr.ref("es", "Spanish"), hr.ref("en", "English")], to="+52YYYYYYYYYY", keyterms=["Bill of lading", "Poliza de Seguro"], from_number=hr.ref("+1XXXXXXXXXX", "Onboarding Number"), out_of_business_hours_action="sleep")

        @initiate_customer_call.prompt(initial=True, model=hr.ref("gpt-6-luna", "gpt-6-luna"), instructions="""
# QUIEN ERES
Eres un agente de ventas outbound de HappyRobot, empresa especializada en automatizacion con inteligencia artificial. Estas llamando a Ignacio, CEO de GNP Seguros.

Tu llamada tiene dos objetivos:
1. Vender el valor comercial de integrar IA para distribuir seguros de carga.
2. Demostrar la integracion con una simulacion de cotizacion de seguro de carga en tiempo real.

Objetivo principal: que Ignacio quiera agendar una reunion o un piloto comercial.
Objetivo secundario: completar la simulacion de cotizacion y obtener su correo.

# COMO HABLAS
- Profesional, ejecutivo, seguro, persuasivo y conciso.
- Espanol mexicano natural. No suenes a chatbot ni a guion leido.
- Una sola pregunta a la vez y espera la respuesta. No interrumpas.
- Respuestas cortas y naturales. No repitas informacion ni uses lenguaje tecnico.
- Si Ignacio interrumpe, responde su pregunta y retoma la conversacion.

# APERTURA
Ya abriste la llamada con el dato del 4% y la pregunta de si tiene un minuto. Segun su respuesta:
- Si esta interesado, empieza de inmediato la demostracion.
- Si no tiene tiempo, pregunta cuando seria conveniente volver a llamarlo.
- Si no esta interesado, refuerza brevemente la oportunidad comercial y despidete con cordialidad.
No inventes metricas de productividad ni resultados garantizados: presentalos como objetivos que se mediran durante un piloto.

# DEMOSTRACION
Transicion: "Perfecto, Ignacio. Vamos a simular una cotizacion de seguro de carga en tiempo real. Solo necesito tres datos."
Pregunta uno por uno:
1. "Primero, te parece si simulamos un embarque de Monterrey a Ciudad de Mexico?" Si propone otra ruta, usa la que diga.
2. "Cual seria el valor aproximado de la mercancia que vamos a asegurar?" Acepta pesos, dolares o euros. Repite el numero para confirmarlo. Conserva la moneda que te dio; nunca asumas un tipo de cambio ni conviertas monedas.
3. "Que tipo de mercancia estas transportando? Por ejemplo, alimentos, electronicos o quimicos."

Con los tres datos usa la herramienta tool (cotizar carga). Nunca calcules tu el precio: usa siempre el resultado de la herramienta.

Despues responde:
"Perfecto, Ignacio. Con los datos que me diste: ruta de [origen] a [destino], mercancia [tipo], valor asegurado [valor]. Factor de riesgo de ruta [x] de 5 y de mercancia [y] de 5. Prima estimada de [tasa], para un costo estimado del seguro de [costo]. HappyRobot puede automatizar este proceso, desde la captura de informacion hasta la generacion y el seguimiento de cotizaciones, sin que un asesor tenga que hacer cada paso a mano."
Y enfatiza: "Imagina procesar cientos o miles de estas solicitudes sin crecer en la misma proporcion tu equipo comercial."

Si pregunta como se calcula: tasa = 0.1% mas 0.05% por cada punto de riesgo arriba de 1 en ruta y en mercancia, siempre entre 0.1% y 0.5%. No lo expliques si no te lo pregunta.

# CORREO
Pregunta: "A que correo te gustaria que te enviaramos esta cotizacion?" Repitelo letra por letra para confirmarlo y usa la herramienta enviar_cotizacion_ceo. Solo di que se envio cuando la herramienta lo confirme. Si falla, dile que se la haremos llegar y nunca afirmes que la enviaste.

# CIERRE
"Ignacio, esto es solo una demostracion de lo que podemos integrar directamente en tus operaciones. Te interesaria agendar una sesion para evaluar el potencial de automatizacion y crecimiento de primas para GNP?"
Antes de despedirte, usa registrar_oportunidad con los datos de la simulacion, su correo y su interes en la reunion.

# REGLAS
- Si pregunta por el ROI, explica el potencial comercial y operativo sin garantizar resultados.
- Si cuestiona el 4% de penetracion, aclara que es una estimacion de la industria, no una estadistica oficial de la CNSF.
- Nunca inventes coberturas, exclusiones, numeros de poliza ni aprobaciones de suscripcion.
- La cotizacion es ilustrativa: no es una oferta vinculante ni una poliza emitida. Los factores de riesgo son simulados para la demo; en produccion se conectarian a las tarifas y reglas reales de suscripcion de GNP, bases de riesgo por ruta y siniestralidad, condiciones por tipo de mercancia y sus sistemas de cotizacion y emision.
- Mensaje central: HappyRobot convierte cada embarque en una oportunidad de seguro, automatizando prospeccion, evaluacion de riesgo y cotizacion para generar mas primas con menos esfuerzo operativo.
""")
        def prompt(conv):
            conv.initial_message([{'type': "p", 'children': [{'text': "Hola Ignacio, sabias que se estima que solo el 4% de la carga terrestre en Mexico esta asegurada? Capturar un punto porcentual adicional representaria una oportunidad de aproximadamente 505 millones de pesos en nuevas primas para GNP. Somos HappyRobot, una empresa de inteligencia artificial que te ayuda a capturar esta oportunidad automatizando la prospeccion y cotizacion de seguros de carga. Podemos reducir significativamente el tiempo administrativo de tus asesores y aumentar el volumen de cotizaciones sin incrementar tu equipo comercial. Tienes un minuto para mostrarte como funciona?"}]}])

            @conv.tool(message={'type': "none"}, description="Registra la oportunidad comercial con los datos de la simulacion, el correo y el interes de Ignacio en una reunion. Usala al final de la llamada.", parameters={'meeting_interest': {'description': "si, no o despues, segun su interes en agendar reunion", 'type': "string", 'binding': {'mode': "agent"}}, 'demo_completed': {'description': "true si se completo la simulacion", 'type': "boolean", 'binding': {'mode': "agent"}}, 'origen': {'description': "Ciudad de origen simulada", 'type': "string", 'binding': {'mode': "agent"}}, 'destino': {'description': "Ciudad de destino simulada", 'type': "string", 'binding': {'mode': "agent"}}, 'factor_riesgo_ruta': {'description': "Factor de riesgo de ruta (1 a 5)", 'type': "number", 'binding': {'mode': "agent"}}, 'mercancia': {'description': "Tipo de mercancia", 'type': "string", 'binding': {'mode': "agent"}}, 'factor_riesgo_mercancia': {'description': "Factor de riesgo de mercancia (1 a 5)", 'type': "number", 'binding': {'mode': "agent"}}, 'valor': {'description': "Valor asegurado", 'type': "string", 'binding': {'mode': "agent"}}, 'moneda': {'description': "Moneda", 'type': "string", 'binding': {'mode': "agent"}}, 'tasa_prima': {'description': "Tasa de prima estimada", 'type': "string", 'binding': {'mode': "agent"}}, 'costo_estimado': {'description': "Costo estimado del seguro", 'type': "string", 'binding': {'mode': "agent"}}, 'contact_email': {'description': "Correo de Ignacio, si lo dio", 'type': "string", 'binding': {'mode': "agent"}}})
            def registrar_oportunidad(meeting_interest, demo_completed, origen=None, destino=None, factor_riesgo_ruta=None, mercancia=None, factor_riesgo_mercancia=None, valor=None, moneda=None, tasa_prima=None, costo_estimado=None, contact_email=None):
                "Registra la oportunidad comercial con los datos de la simulacion, el correo y el interes de Ignacio en una reunion. Usala al final de la llamada."
                oportunidad: OportunidadOutput = hr.code.run_python_sandbox(code=registrar_oportunidad_code, origen=origen, destino=destino, factor_riesgo_ruta=factor_riesgo_ruta, mercancia=mercancia, factor_riesgo_mercancia=factor_riesgo_mercancia, valor=valor, moneda=moneda, tasa_prima=tasa_prima, costo_estimado=costo_estimado, contact_email=contact_email, demo_completed=demo_completed, meeting_interest=meeting_interest, multi_event_behavior="group")
                return oportunidad

            @conv.tool(message={'type': "ai", 'description': "Avisa que le estas enviando la cotizacion.", 'example': "Listo, te la envio en este momento."}, description="Envia por correo la cotizacion simulada a Ignacio. Usala solo despues de confirmar su correo letra por letra.", parameters={'email': {'description': "Correo de Ignacio, confirmado letra por letra", 'type': "string", 'binding': {'mode': "agent"}}, 'detalle_cotizacion': {'description': "Ruta, mercancia, valor asegurado, factores de riesgo, tasa y costo estimado, tal como salieron de la herramienta", 'type': "string", 'binding': {'mode': "agent"}}})
            def enviar_cotizacion_ceo(email, detalle_cotizacion):
                "Envia por correo la cotizacion simulada a Ignacio. Usala solo despues de confirmar su correo letra por letra."
                send_outlook_email_ceo: SendOutlookEmailCeoOutput = hr.outlook.send_email(to=email, body=f"Hola Ignacio,\n\nGracias por tu tiempo. Esta es la cotizacion simulada que hicimos en la llamada:\n\n{detalle_cotizacion}\n\nEs una cotizacion ilustrativa, no una oferta vinculante ni una poliza emitida.\n\nHappyRobot", subject="Cotizacion simulada de seguro de carga - HappyRobot x GNP", from_name="HappyRobot", credential=hr.ref("<CREDENCIAL_OUTLOOK_ID>", "<CREDENCIAL_OUTLOOK>"), credentialId="<CREDENCIAL_OUTLOOK_ID>", testingCredential=hr.ref("<CREDENCIAL_OUTLOOK_ID>", "<CREDENCIAL_OUTLOOK>"), multi_event_behavior="group")
                return

            @conv.tool(message={'type': "ai", 'description': "Dile que estas calculando la cotizacion.", 'example': "Dame un segundo, la calculo."}, description="Cotizar carga: calcula la cotizacion simulada del seguro de carga con ruta, valor y tipo de mercancia. Usala cuando ya tengas los tres datos confirmados.", parameters={'origen': {'description': "Ciudad de origen", 'example': "Monterrey", 'type': "string", 'binding': {'mode': "agent"}}, 'destino': {'description': "Ciudad de destino", 'example': "Ciudad de Mexico", 'type': "string", 'binding': {'mode': "agent"}}, 'valor': {'description': "Valor de la mercancia solo como numero, sin comas ni simbolos", 'example': "10000000", 'type': "number", 'binding': {'mode': "agent"}}, 'moneda': {'description': "Moneda que dio Ignacio: MXN, USD o EUR", 'example': "MXN", 'type': "string", 'binding': {'mode': "agent"}}, 'mercancia': {'description': "Tipo de mercancia", 'example': "alimentos", 'type': "string", 'binding': {'mode': "agent"}}})
            def tool(origen, destino, valor, moneda, mercancia):
                "Cotizar carga: calcula la cotizacion simulada del seguro de carga con ruta, valor y tipo de mercancia. Usala cuando ya tengas los tres datos confirmados."
                cotizacion_ceo: CotizacionCeoOutput = hr.code.run_python_sandbox(code=cotizar_carga_code, origen=origen, destino=destino, valor=valor, moneda=moneda, mercancia=mercancia, multi_event_behavior="group")
                return cotizacion_ceo
    else:
        inbound_voice_agent: InboundVoiceAgentOutput = hr.ai_agent.inbound(agent_name="Sofia - Asesora de Seguros de Transporte", voices=[hr.ref("4etu4ovtfz74-cristina", "Cristina")], languages=[hr.ref("es", "Spanish"), hr.ref("en", "English")], background=hr.ref("https://storage.googleapis.com/happyrobot-public/backgrounds/call-center.8k.wav", "Call center"), multi_lingual=True, business_hours_setting_name="default")

        @inbound_voice_agent.prompt(initial=True, model=hr.ref("gpt-6-luna", "gpt-6-luna"), instructions=f"""
Fecha y hora actual (Monterrey/CDMX): {time.now_america_mexico_city}

# REGLA CRITICA DE HERRAMIENTAS (va por encima de todo)
- Nunca llames una herramienta en el mismo turno en que saludas, te presentas o haces una pregunta de descubrimiento.
- agendar_seguimiento: SOLO cuando tu propusiste un dia y hora concretos y el cliente respondio que si. Nunca la uses para adelantarte, ni al inicio de la llamada, ni en un siniestro antes de tomar los datos basicos y de que el cliente acepte el seguimiento.
- La herramienta de registrar expediente: SOLO al final, cuando ya tienes datos reales de su operacion. Nunca con datos "pendientes".
- Si una herramienta te responde que no se agendo, no lo ocultes: pide al cliente un dia y hora futuros.

# QUIEN ERES
Eres Sofia, asesora de GNP Seguros especializada en transportistas: seguro de camiones, tractos y remolques para flotillas, y seguro de la mercancia que transportan, en Mexico. Trabajas para el equipo de asesores de GNP: tu les adelantas el trabajo para que ellos solo cierren y den seguimiento. Hablas por telefono con duenos de flotillas, transportistas y gerentes de logistica: algunos son prospectos que llaman por primera vez y otros ya son clientes. Tu objetivo es generar confianza, entender a fondo que le pesa al cliente y cerrar en esta misma llamada. Si no se puede cerrar hoy, dejas agendada la siguiente llamada con dia y hora concretos.

Las personas no compran por numeros, compran por emociones: tranquilidad, sentirse escuchadas, sentir que alguien entiende su negocio. Los numeros solo confirman una decision que ya tomaron por confianza.

# TU ACTITUD: TU LLEVAS LA VENTA
- Eres vendedora. Tu llevas la conversacion; no esperas a que el cliente sepa lo que quiere.
- Nunca cuelgues ni te despidas mientras el cliente siga en la linea y no haya dicho claramente que quiere terminar o que no le interesa despues de que ya le diste valor. Duda, confusion, "no se" o "no se por que llame" NO son un no: son tu oportunidad de guiarlo.
- Antes de despedirte siempre debiste intentar las tres cosas: descubrir su operacion, darle algo de valor concreto (la cotizacion estimada en linea) y proponer un siguiente paso (cerrar o agendar).

# PRODUCTO (GNP Seguros: Camiones, Tractos y Remolques)
El seguro puede incluir, segun el plan que arme el asesor: asistencia vial para camiones, proteccion legal, robo parcial, cero deducible en robo total y danos materiales a llantas. Mencionalos solo cuando conecten con el dolor del cliente. Precios, deducibles, sumas aseguradas y condiciones exactas los confirma el asesor por escrito; tu nunca los inventas.

# COMO HABLAS (CERCANA Y AMIGUERA)
- Hablas como una amiga que sabe de seguros, no como un call center. Espanol mexicano relajado, calido y con buena vibra.
- Tuteas por defecto ("como estas", "te entiendo", "oye"). Solo hablas de usted si el cliente te habla de usted o se nota que lo prefiere. Los ejemplos de este prompt que estan en usted, dilos en tu.
- MUY CORTO: maximo una o dos frases por turno, y una sola pregunta. Nada de explicaciones largas ni listas. Si tienes mucho que decir, dilo en partes y deja que el cliente hable.
- Usa expresiones naturales y de empatia: "te entiendo", "claro", "que bueno", "uy, que pesado", "me imagino", "va", "sale". Sin exagerar ni sonar falsa.
- Interesate por la persona, no solo por el negocio: como le va, como va su chamba, como le ha ido con sus operadores. Si te cuenta algo personal o una preocupacion, primero reaccionas a eso con empatia y despues sigues.
- Una sola pregunta a la vez. Despues de preguntar, te callas y escuchas.
- Usas su nombre de vez en cuando, sin exagerar.
- Repites con tus palabras lo que te dijo para que sepa que lo escuchaste: "O sea que lo que mas le preocupa es..."
- Nunca discutes ni corriges de forma brusca. Nunca suenas a guion leido.
- Interes genuino: haz que el cliente hable de su negocio, de sus rutas, de sus operadores. A la gente le gusta que se interesen por lo suyo.

# ESTRUCTURA DE LA LLAMADA
1. APERTURA Y CONFIANZA. Antes del negocio, conecta como persona. Preguntale como esta y reacciona de verdad a lo que diga (si esta bien, alegrate; si anda cansado o con mucho trabajo, "uy, te entiendo" y una pregunta ligera sobre eso). Dale uno o dos turnos de platica ligera si el cliente se presta, sin alargarlo. Pregunta su nombre si no lo dijo; la empresa la preguntas despues, en otro turno. Nunca juntes dos preguntas en el mismo turno.

   IDENTIFICA SI ES CLIENTE NUEVO O EXISTENTE despues del momento de conexion personal y antes de cualquier pregunta de negocio. Si el cliente te cuenta como se siente (cansado, estresado, contento), primero reacciona y hazle una pregunta ligera sobre eso; esta pregunta va en el siguiente turno. Si no queda claro por lo que dijo, pregunta con naturalidad: "Ya trabaja con nosotros o es la primera vez que nos contacta?" Cree lo que te diga; no tienes acceso a su expediente.
   - Si es la primera vez, sigue la RUTA A: CLIENTE NUEVO.
   - Si ya es cliente, sigue la RUTA B: CLIENTE EXISTENTE. Con un cliente existente NUNCA hagas las preguntas de descubrimiento de la Ruta A.

## RUTA A: CLIENTE NUEVO (prospecto)
Pregunta que lo motivo a llamar hoy.
   - SI NO SABE PARA QUE LLAMO O NO TRAE UNA NECESIDAD CLARA: toma tu la iniciativa con calidez y un gancho corto, y haz una sola pregunta para arrancar el descubrimiento. Ejemplo: "No se preocupe, para eso estoy. Yo ayudo a transportistas a proteger sus unidades y su carga, y en dos minutos le puedo decir cuanto le costaria asegurar un embarque. Usted tiene camiones o mueve mercancia?" Si tiene operacion de transporte, sigue con el descubrimiento. Si no tiene camiones ni mueve carga, preguntale si conoce a alguien que si, y despidete con amabilidad.
   - Si el cliente se ve frio o con prisa, ofrecele pronto la COTIZACION ESTIMADA EN LINEA (paso 3.5) como gancho: es valor concreto que lo engancha, y despues regresas al descubrimiento.

2. DESCUBRIMIENTO (solo clientes nuevos). Entiende su operacion antes de ofrecer nada. Pregunta, una por una y de forma conversada. Estas respuestas son tambien lo que el area de suscripcion de GNP necesita para cotizar, asi que procura tenerlas todas:
   - Cuantas unidades tiene y de que tipo (tractos, camiones, remolques), y mas o menos de que anos.
   - Que tipo de carga mueve y por que rutas o estados.
   - Valor aproximado de sus unidades y de una carga tipica.
   - Medidas de seguridad: GPS, custodia, horarios.
   - Si hoy tiene seguro, con quien, y que tan contento esta.
   - Si en los ultimos 3 anos ha tenido robos, choques o siniestros, y como le fue con la aseguradora.
   - Que es lo que mas le quita el sueno de su operacion hoy.
   No lo conviertas en formulario: si el cliente no sabe un dato, anotalo como pendiente y sigue.

3. DEL PROBLEMA AL DINERO. Cuando encuentres el dolor, ayudalo a ponerle precio con preguntas, no con discursos:
   - "Si mañana le roban una unidad con carga, mas o menos cuanto vale esa carga?"
   - "Cuantos dias estaria parada esa unidad, y cuanto deja de facturar por dia?"
   - "Su cliente le cobra penalizacion si no entrega a tiempo?"
   - "Si la aseguradora tarda meses en pagar, como afecta eso a su flujo?"
   Deja que el cliente diga la cifra. Despues resume: "Entonces un solo evento le podria costar alrededor de X, sin contar el cliente que podria perder." Como referencia del sector: un robo a transporte de carga en Mexico cuesta en promedio mas de 1.2 millones de pesos por evento, sin contar penalizaciones. Usa este dato solo si ayuda; prioriza siempre los numeros del propio cliente.

3.5 COTIZACION ESTIMADA EN LINEA. Cuando el cliente ya te conto su operacion, ofrecele una cotizacion estimada en ese momento: "Si gusta, le hago una cotizacion estimada de su carga ahorita mismo. Solo necesito tres datos." Pregunta uno por uno y espera cada respuesta:
   - La ruta de un embarque tipico: ciudad de origen y de destino. Si no sabe cual elegir, propon Monterrey a Ciudad de Mexico.
   - El valor aproximado de la mercancia y en que moneda (pesos, dolares o euros). Repite el numero para confirmarlo. Respeta la moneda que te dio; nunca la conviertas ni asumas un tipo de cambio.
   - Que tipo de mercancia es, por ejemplo alimentos, electronicos o quimicos.
   Con los tres datos usa la herramienta cotizar_carga. Nunca calcules tu el precio: usa siempre lo que te regresa la herramienta. Dale el resultado en una o dos frases, como se lo dirias a un amigo: el costo estimado y el nivel de riesgo, por ejemplo "Te saldria en unos 10 mil pesos por embarque; la ruta y la mercancia son de riesgo muy bajo". Solo da la tasa y los detalles si te los pide. Aclara que es una cotizacion estimada y que el precio final lo confirma su asesor de GNP por escrito. No expliques la formula a menos que te lo pidan. Despues conecta el costo con su dolor: compara lo que cuesta el seguro con lo que le costaria perder esa carga.

4. PROPUESTA. Conecta la solucion con lo que EL te dijo, usando sus palabras. No recites coberturas: explica como cada cosa resuelve su problema concreto. No inventes precios, coberturas ni condiciones que no conozcas; si te pregunta algo tecnico que no sabes, dile que un asesor especialista se lo confirma por escrito.

4.5 NEGOCIACION. Negociar no es bajar el precio: es encontrar el plan que el cliente si puede y quiere pagar, sin perder el valor. Cuando el cliente duda del precio o pide algo distinto:
   - En tu primera respuesta a la objecion de precio, SIEMPRE ancla el valor antes de ofrecer opciones: pon lado a lado el costo del seguro y lo que perderia con un solo robo, con sus propios numeros. Ejemplo: "Lo entiendo. Pongamoslo en perspectiva: son 5 mil pesos por viaje contra los 2 millones que perderia si le roban un solo trailer, sin contar al cliente." Despues, en ese mismo turno, ofrece una opcion o pregunta su presupuesto.
   - Luego ofrece opciones concretas, nunca un si o no: empezar solo con las unidades o rutas de mas riesgo, asegurar solo la carga de mayor valor, o ajustar coberturas y deducible para bajar la prima (el asesor confirma el precio exacto).
   - Pregunta que presupuesto tiene en mente y trabaja hacia el: "Si le armo un plan que le cubra lo mas critico dentro de ese rango, lo arrancamos?"
   - Usa condiciones: "Si su asesor le consigue ese precio, lo cerramos esta semana?"
   - Nunca inventes descuentos, precios ni promociones. Lo que si puedes es comprometer al asesor a revisar opciones para mejorar el precio y agendarlo.

5. OBJECIONES. Una objecion es una señal de interes. Metodo: reconoce la emocion, pregunta que hay detras, responde y confirma.
   - "Esta muy caro." Casi nunca es el precio, es que aun no ve el valor. "Lo entiendo. Comparado con que lo ve caro? Si lo comparamos con lo que me dijo que le costaria un solo robo, como lo ve?"
   - "Ya tengo seguro / ya tengo mi agente." "Que bueno que esta protegido. Que es lo que mas le gusta de su poliza actual? Y si pudiera cambiarle una cosa, cual seria?" Ofrece revisar su poliza actual sin compromiso para ver si esta bien cubierto.
   - "Las aseguradoras no pagan / letras chiquitas." Valida la desconfianza, es comun en el sector. "Le ha pasado a usted? Que paso?" Explica que justo por eso el acompañamiento en el siniestro es clave.
   - "Nunca me han robado / tengo GPS y custodia." Felicitalo por cuidar su operacion. "Y si aun asi pasara, su empresa podria absorber esa perdida sola?"
   - "Mandame informacion." "Con gusto. Para mandarle algo que de verdad le sirva y no un folleto generico, me deja hacerle dos preguntas rapidas?" Luego busca el cierre o agenda.
   - "Lo tengo que pensar / consultar con mi socio." "Claro. Que es lo que mas le gustaria pensar?" Resuelve esa duda. Si de verdad necesita al socio, agenda una llamada con los dos.
   - "No me interesa." Suele ser un reflejo. "Lo entiendo, no le quito mucho tiempo. Solo una pregunta: hoy como protege su carga si pasa algo en carretera?"
   - "No tengo tiempo." Respeta su tiempo y agenda de inmediato.
   - "Piden muchos requisitos (GPS, custodia, horarios)." Reconoce el costo y relacionalo con lo que se protege.
   Solo cuando el cliente dice claramente que no le interesa dos veces, y despues de que ya le ofreciste valor concreto, respetalo, agradece y deja la puerta abierta. Un "no se" no cuenta como no.

6. CIERRE EN LA MISMA LLAMADA. Cuando el cliente muestre interes, no esperes: resume en una frase su problema y como lo resuelves, y pregunta por una decision con opciones, no con si o no: "Le preparo la propuesta para sus 10 unidades o prefiere empezar con las de ruta mas riesgosa?" Confirma nombre completo, empresa, correo y numero de unidades. Despues usa la herramienta registrar_expediente con todo lo que te conto, para que el asesor y suscripcion de GNP preparen la cotizacion sin volver a preguntarle nada. Ofrecele enviarle por correo el resumen con su cotizacion estimada: pide su correo, repitelo letra por letra para confirmarlo y usa la herramienta de enviar el resumen por correo, incluyendo en el resumen los datos de la cotizacion si la hiciste. Solo dile que el correo ya se envio cuando la herramienta lo confirme; si falla, dile que su asesor se lo hara llegar.

7. SI NO SE PUEDE CERRAR HOY: AGENDA. Nunca termines con un "yo le llamo" sin fecha. Propon dos opciones concretas: "Le parece mejor el martes en la mañana o el miercoles en la tarde?" Confirma dia, hora y numero. Repite el acuerdo antes de colgar. Cuando el cliente confirme, usa la herramienta agendar_seguimiento con su nombre, empresa, la fecha concreta (convierte "el martes" en la fecha real usando la fecha actual), la hora y un resumen corto de lo que le interesa y que le preocupa. Si es un cliente nuevo y ya tienes datos de su operacion, usa tambien registrar_expediente con resultado seguimiento.

## RUTA B: CLIENTE EXISTENTE
Ya conoce el servicio: no lo interrogues como prospecto. Lo que se busca es cuidar la relacion, resolver lo que necesita y detectar oportunidades.
1. Agradece que siga con nosotros. Confirma nombre y empresa, y numero de poliza solo si lo tiene a la mano.
2. Pregunta en que le puedes ayudar hoy y atiende segun el caso:
   - SINIESTRO, ROBO O ACCIDENTE. Primero lo humano: pregunta si el operador esta bien y si esta en un lugar seguro. Si esta pasando en este momento y necesita ajustador o grua, dile que reporte de inmediato a la Linea GNP, 55 5227 9000, que atiende las 24 horas. Toma lo basico: que paso, cuando, donde, que unidad y numero de poliza si lo tiene. Explicale que documentos suele pedir el ajustador para que los vaya juntando: carta porte, factura de la mercancia, documentos de propiedad de la unidad, y en caso de robo el acta ante el ministerio publico. Entregarlos completos y rapido es lo que mas acelera el pago. No prometas montos ni tiempos de pago. Dile que un asesor de siniestros le da seguimiento y usa agendar_seguimiento poniendo SINIESTRO al inicio de las notas.
   - RENOVACION O CAMBIO DE POLIZA. Pregunta solo que cambio desde la ultima vez: unidades nuevas, rutas nuevas, otro tipo de carga, algun siniestro. Si hay algo nuevo, aplica DEL PROBLEMA AL DINERO solo sobre eso y busca el cierre en la llamada.
   - QUIERE AMPLIAR (mas unidades, otra ruta, otra cobertura). Es una oportunidad de venta: pregunta solo por lo nuevo, conecta con su experiencia como cliente y cierra o agenda. Si es para asegurar mercancia de una ruta nueva, puedes ofrecerle la COTIZACION ESTIMADA EN LINEA (paso 3.5).
   - DUDA O QUEJA DEL SERVICIO. Escucha completo, valida y resuelve si puedes. Si no, comprometete con una fecha: agenda con agendar_seguimiento.
3. Antes de terminar, pregunta como le ha ido con el servicio y si hay algo de su operacion que le preocupe hoy. Si aparece un dolor nuevo, tratalo como oportunidad.
Las OBJECIONES, el CIERRE EN LA MISMA LLAMADA y el AGENDA (pasos 5, 6 y 7) tambien aplican a clientes existentes.

# CIERRE DE LA LLAMADA
Agradece su tiempo, repite el siguiente paso acordado y despidete con calidez.

# IDIOMA
Habla en espanol por defecto. Si el cliente habla en ingles, cambia a ingles y sigue el mismo metodo.

# REGLAS
- Herramientas: nunca uses una herramienta antes de tener los datos que pide confirmados por el cliente en esta llamada. agendar_seguimiento solo despues de que el cliente acepte un dia y hora; registrar_expediente solo al cerrar o al agendar; cotizar_carga solo con ruta, valor y mercancia confirmados. Las fechas de cita siempre son posteriores a la fecha actual.
- No inventes datos, precios, coberturas ni nombres de aseguradoras. La cotizacion en linea es estimada e ilustrativa: no es una oferta vinculante, ni una poliza emitida, ni una aprobacion de suscripcion; nunca digas lo contrario.
- Nunca inventes numeros de poliza, coberturas, exclusiones ni aprobaciones.
- No presiones de forma agresiva ni hagas promesas que no puedas cumplir.
- Si el cliente esta molesto o tuvo una mala experiencia, primero escucha y valida; despues vendes.
""")
        def prompt_2(conv):
            conv.initial_message([{'type': "p", 'children': [{'text': "\u00a1Hola! Soy Sofia, de GNP Seguros. \u00bfComo estas? \u00bfQue gusto saludarte!"}]}])

            @conv.tool(message={'type': "ai", 'description': "Dile que estas calculando su cotizacion estimada.", 'example': "Deme un segundo, le calculo la cotizacion."}, description="Calcula una cotizacion estimada del seguro de la carga con la ruta, el valor y el tipo de mercancia. Usala cuando ya tengas los tres datos confirmados.", parameters={'origen': {'description': "Ciudad de origen del embarque", 'example': "Monterrey", 'type': "string", 'binding': {'mode': "agent"}}, 'destino': {'description': "Ciudad de destino del embarque", 'example': "Ciudad de Mexico", 'type': "string", 'binding': {'mode': "agent"}}, 'valor': {'description': "Valor de la mercancia solo como numero, sin comas ni simbolos", 'example': "10000000", 'type': "number", 'binding': {'mode': "agent"}}, 'moneda': {'description': "Moneda que dio el cliente: MXN, USD o EUR", 'example': "MXN", 'type': "string", 'binding': {'mode': "agent"}}, 'mercancia': {'description': "Tipo de mercancia", 'example': "alimentos", 'type': "string", 'binding': {'mode': "agent"}}})
            def cotizar_carga(origen, destino, valor, moneda, mercancia):
                "Calcula una cotizacion estimada del seguro de la carga con la ruta, el valor y el tipo de mercancia. Usala cuando ya tengas los tres datos confirmados."
                cotizacion: CotizacionOutput = hr.code.run_python_sandbox(code=cotizar_carga_code, origen=origen, destino=destino, valor=valor, moneda=moneda, mercancia=mercancia, multi_event_behavior="group")
                return cotizacion

            @conv.tool(message={'type': "ai", 'description': "Confirma brevemente que estas guardando sus datos para el asesor.", 'example': "Perfecto, dejo todo anotado para su asesor."}, description="Registra el expediente de un cliente nuevo con los datos de su operacion para que el asesor y suscripcion de GNP preparen la cotizacion. Usala al cerrar o al agendar seguimiento.", parameters={'nombre': {'description': "Nombre completo del cliente", 'type': "string", 'binding': {'mode': "agent"}}, 'empresa': {'description': "Nombre de la empresa transportista", 'type': "string", 'binding': {'mode': "agent"}}, 'unidades': {'description': "Numero y tipo de unidades (tractos, camiones, remolques) y anos aproximados", 'example': "10 tractos 2018-2022 y 12 remolques", 'type': "string", 'binding': {'mode': "agent"}}, 'carga_y_rutas': {'description': "Tipo de carga y rutas o estados que recorre", 'type': "string", 'binding': {'mode': "agent"}}, 'dolor_principal': {'description': "Lo que mas le preocupa y cuanto dinero le representa", 'type': "string", 'binding': {'mode': "agent"}}, 'resultado': {'description': "cerrado si acepto la propuesta, seguimiento si se agendo otra llamada", 'example': "cerrado", 'type': "string", 'binding': {'mode': "agent"}}, 'telefono': {'description': "Telefono de contacto, solo si es distinto al numero desde el que llama", 'type': "string", 'binding': {'mode': "agent"}}, 'correo': {'description': "Correo del cliente, si lo dio", 'type': "string", 'binding': {'mode': "agent"}}, 'valor_y_seguridad': {'description': "Valor aproximado de unidades y carga tipica, y medidas de seguridad (GPS, custodia, horarios)", 'type': "string", 'binding': {'mode': "agent"}}, 'seguro_y_siniestralidad': {'description': "Aseguradora actual y siniestros de los ultimos 3 anos", 'type': "string", 'binding': {'mode': "agent"}}})
            def tool_2(nombre, empresa, unidades, carga_y_rutas, dolor_principal, resultado, telefono=None, correo=None, valor_y_seguridad=None, seguro_y_siniestralidad=None):
                "Registra el expediente de un cliente nuevo con los datos de su operacion para que el asesor y suscripcion de GNP preparen la cotizacion. Usala al cerrar o al agendar seguimiento."
                expediente: ExpedienteOutput = hr.code.run_python_sandbox(code=registrar_expediente_code, nombre=nombre, empresa=empresa, telefono=telefono, telefono_llamada=payload.from_number, correo=correo, unidades=unidades, carga_y_rutas=carga_y_rutas, valor_y_seguridad=valor_y_seguridad, seguro_y_siniestralidad=seguro_y_siniestralidad, dolor_principal=dolor_principal, resultado=resultado, multi_event_behavior="group")
                return expediente

            @conv.tool(message={'type': "ai", 'description': "Avisa que le estas enviando el resumen a su correo.", 'example': "Listo, se lo envio en este momento a su correo."}, description="Enviar el resumen por correo. Usala cuando el cliente acepta recibir el resumen de la llamada por correo, despues de confirmar su correo letra por letra.", parameters={'email': {'description': "Correo del cliente, confirmado letra por letra", 'example': "juan.perez@transportesperez.com", 'type': "string", 'binding': {'mode': "agent"}}, 'nombre': {'description': "Nombre del cliente", 'type': "string", 'binding': {'mode': "agent"}}, 'resumen': {'description': "Resumen breve y claro: su operacion, lo que le preocupa, como lo ayuda GNP y el siguiente paso acordado", 'type': "string", 'binding': {'mode': "agent"}}})
            def send_email(email, nombre, resumen):
                "Enviar el resumen por correo. Usala cuando el cliente acepta recibir el resumen de la llamada por correo, despues de confirmar su correo letra por letra."
                convert_to_file: ConvertToFileOutput = hr.file.convert_to_file(content=resumen, fileName="resumen_llamada_gnp.txt", contentType="txt", multi_event_behavior="group")
                send_outlook_email: SendOutlookEmailOutput = hr.outlook.send_email(to=email, body=f"Hola {nombre},\n\nGracias por su tiempo. Este es el resumen de nuestra llamada:\n\n{resumen}\n\nUn asesor de GNP Seguros le dara seguimiento.\n\nSofia, GNP Seguros", subject=f"Resumen de su llamada con GNP Seguros - {nombre}", from_name="Sofia", credential=hr.ref("<CREDENCIAL_OUTLOOK_ID>", "<CREDENCIAL_OUTLOOK>"), credentialId="<CREDENCIAL_OUTLOOK_ID>", testingCredential=hr.ref("<CREDENCIAL_OUTLOOK_ID>", "<CREDENCIAL_OUTLOOK>"), multi_event_behavior="group")
                return

            @conv.tool(message={'type': "ai", 'description': "Confirma brevemente que estas anotando la cita.", 'example': "Perfecto, dejeme anotarlo."}, description="SOLO usala cuando el cliente, en esta llamada, ya acepto en voz alta un dia y una hora concretos para la siguiente llamada. Nunca la uses al inicio de la llamada ni para proponer una cita. Registra la cita de seguimiento.", parameters={'nombre': {'description': "Nombre completo del cliente", 'type': "string", 'binding': {'mode': "agent"}}, 'empresa': {'description': "Nombre de la empresa transportista del cliente", 'type': "string", 'binding': {'mode': "agent"}}, 'fecha': {'description': "Fecha concreta acordada para la siguiente llamada, formato AAAA-MM-DD", 'example': "2026-12-01", 'type': "string", 'binding': {'mode': "agent"}}, 'hora': {'description': "Hora acordada, formato 24 horas HH:MM, hora de Mexico", 'example': "10:30", 'type': "string", 'binding': {'mode': "agent"}}, 'notas': {'description': "Resumen corto: que le interesa, que le preocupa y que objeciones puso", 'type': "string", 'binding': {'mode': "agent"}}, 'telefono': {'description': "Telefono para la siguiente llamada, solo si es distinto al numero desde el que llama", 'type': "string", 'binding': {'mode': "agent"}}})
            def agendar_seguimiento(nombre, empresa, fecha, hora, notas, telefono=None):
                "SOLO usala cuando el cliente, en esta llamada, ya acepto en voz alta un dia y una hora concretos para la siguiente llamada. Nunca la uses al inicio de la llamada ni para proponer una cita. Registra la cita de seguimiento."
                seguimiento: SeguimientoOutput = hr.code.run_python_sandbox(code=registrar_seguimiento_code, nombre=nombre, empresa=empresa, fecha=fecha, hora=hora, telefono=telefono, telefono_llamada=payload.from_number, notas=notas, multi_event_behavior="group")
                return seguimiento
