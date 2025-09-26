from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .. import schemas
from ..core.database import SessionLocal
from ..services.appointment_service import start_new_appointment_flow, handle_patient_response
from ..graph_workflow import app_graph

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# @router.post("/start-process", response_model=schemas.TrazabilidadResponse, tags=["Flujo de Citas"])
# def start_appointment_process(
#     request: schemas.ProcessStartRequest,
#     db: Session = Depends(get_db)
# ):
#     """
#     Inicia el proceso de agendamiento para un paciente.
#     """
#     return start_new_appointment_flow(request=request, db=db)

@router.post("/start-process", tags=["Flujo de Citas"])
def start_appointment_process(
    request: schemas.ProcessStartRequest
):
    """
    Inicia el proceso de agendamiento para un paciente usando el flujo de LangGraph.
    """

    initial_state: dict = {
        "paciente_id": request.paciente_id,
        "cita_id": request.cita_id,
        "estado_flujo": "INICIO",
        "ediciones_realizadas": 0,
        "historial_conversacion": []
    }

    final_state = app_graph.invoke(initial_state)

    return final_state



@router.post("/whatsapp-webhook", response_model=schemas.TrazabilidadResponse, tags=["Flujo de Citas"])
def receive_whatsapp_message(
    request: schemas.WhatsAppWebhookRequest,
    db: Session = Depends(get_db)
):
    """
    Simula la recepción de un mensaje de respuesta del paciente vía WhatsApp.
    """
    return handle_patient_response(request=request, db=db)