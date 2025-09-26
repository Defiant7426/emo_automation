from typing import TypedDict, List

class GraphState(TypedDict):
    """
    La memoria central que fluye a través del grafo.

    Attributes:
        paciente_id: ID único del paciente.
        cita_id: ID de la cita en el sistema.
        estado_flujo: El estado actual del proceso (ej: "INICIO", "PROPUESTA_GENERADA").
        detalles_cita: Un diccionario con la información de la cita (sede, fecha, etc.).
        historial_conversacion: El log completo del chat con el paciente.
        intencion_paciente: La intención clasificada del último mensaje del paciente.
        ediciones_realizadas: Contador para la regla de "una sola edición".
        respuesta_rag: La respuesta generada por el RAG para el paciente.
    """
    paciente_id: str
    cita_id: str
    estado_flujo: str
    detalles_cita: dict
    historial_conversacion: List[str]
    intencion_paciente: str
    ediciones_realizadas: int
    respuesta_rag: str