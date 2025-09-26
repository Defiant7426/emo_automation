from langgraph.graph import StateGraph, END
from datetime import datetime, timedelta
from .graph_state import GraphState
from .tools import whatsapp_sender

# --- Aqui se encuentran los Nodos de los Agentes ---

def planner_proposer_node(state: GraphState) -> GraphState:
    """
    Nodo del Agente Planificador: genera la propuesta de cita inicial.
    """
    print("--- NODO: PLANIFICADOR (PROPONER CITA) ---")

    # Simulamos una propuesta para "en 3 días hábiles a las 8am"
    propuesta_generada = {
        "sede": "Sede Principal",
        "fecha_hora": (datetime.now() + timedelta(days=3)).strftime("%Y-%m-%d %H:%M:%S"),
        "perfil_emo": "General"
    }

    # Actualizamos el estado con la nueva información
    state['estado_flujo'] = "PROPUESTA_GENERADA"
    state['detalles_cita'] = propuesta_generada

    return state

def notification_node(state: GraphState) -> GraphState:
    """
    Nodo del Agente Notificador: envía la propuesta inicial al paciente.
    """
    print("--- NODO: NOTIFICADOR (ENVIAR PROPUESTA) ---")
    
    # Obtenemos los datos del estado para personalizar el mensaje
    paciente_id = state['paciente_id']
    propuesta = state['detalles_cita']

    # Usamos la herramienta para (simular) el envío
    whatsapp_sender.send_proposal_whatsapp(
        numero=paciente_id,
        propuesta=propuesta
    )

    # Actualizamos el estado del flujo al siguiente paso
    state['estado_flujo'] = "ESPERANDO_CONFIRMACION_PACIENTE"
    
    return state

# --- Definicion del Grafo ---

workflow = StateGraph(GraphState)

workflow.add_node("planner_proposer", planner_proposer_node)
workflow.add_node("notifier", notification_node)

workflow.set_entry_point("planner_proposer") # nodo de entrada
workflow.add_edge("planner_proposer", "notifier") # planner --> notifier
workflow.add_edge("notifier", END) # notifier --> fin

app_graph = workflow.compile()