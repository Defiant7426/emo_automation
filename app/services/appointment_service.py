from sqlalchemy.orm import Session
from datetime import datetime, timedelta, timezone
from .. import schemas
from ..models import models
from ..tools import whatsapp_sender 
from ..agents import conversational_agent, auditor_agent 
from ..tools import final_confirmer 
from .rag_service import rag_service

def start_new_appointment_flow(request: schemas.ProcessStartRequest, db: Session):
    # 1. Creamos el registro en estado "INICIO"
    db_trace = models.TrazabilidadCitas(
        paciente_id=request.paciente_id,
        cita_id=request.cita_id,
        estado="INICIO"
    )
    db.add(db_trace)
    db.commit()

    # 2. El Agente Planificador genera la propuesta
    # (Simulamos una propuesta para "en 3 días hábiles a las 8am")
    propuesta_generada = {
        "sede": "Sede Principal",
        "fecha_hora": (datetime.now() + timedelta(days=3)).strftime("%Y-%m-%d %H:%M:%S"),
        "perfil_emo": "General"
    }
    db_trace.estado = "PROPUESTA_GENERADA"
    db_trace.detalle = {"propuesta_actual": propuesta_generada}
    db.commit()

    # 3. El Agente de Notificaciones envía la propuesta
    whatsapp_sender.send_proposal_whatsapp(
        numero=db_trace.paciente_id, # Usamos el ID del paciente como número de teléfono
        propuesta=propuesta_generada
    )
    db_trace.fecha_propuesta_enviada = datetime.now(timezone.utc)

    # 4. El flujo avanza al estado de espera
    db_trace.estado = "ESPERANDO_CONFIRMACION_PACIENTE"
    db.commit()
    db.refresh(db_trace)

    return db_trace

def handle_patient_response(request: schemas.WhatsAppWebhookRequest, db: Session):
    # 1. Buscar la cita del paciente que está esperando confirmación
    db_trace = db.query(models.TrazabilidadCitas).filter(
        models.TrazabilidadCitas.paciente_id == request.paciente_id,
        models.TrazabilidadCitas.estado == "ESPERANDO_CONFIRMACION_PACIENTE"
    ).first()

    if not db_trace:
        # Aquí se podría manejar el caso de que no se encuentre una cita activa
        return {"error": "No active appointment found for this patient."}

    # 2. El Agente Conversador interpreta la respuesta
    intent = conversational_agent.interpret_response(request.message)

    if intent == "confirmar_propuesta":
        # 3. El paciente ha confirmado. Actualizamos el estado.
        db_trace.estado = "PROPUESTA_CONFIRMADA"
        db.commit()
        auditor_agent.log_event(db, db_trace.cita_id, "Confirmación Paciente", "El paciente confirmó la propuesta de cita.")

        # 4. El Agente Planificador agenda la cita oficialmente en el sistema
        db_trace.estado = "CITA_AGENDADA_EN_SISTEMA"
        db.commit()
        auditor_agent.log_event(db, db_trace.cita_id, "Agendamiento Sistema", "La cita fue registrada oficialmente en el sistema.")

        # 5. El Agente Notificador envía la confirmación final
        final_confirmer.send_final_confirmation(
            email=f"{db_trace.paciente_id}@example.com",
            sms=db_trace.paciente_id,
            details=db_trace.detalle['propuesta_actual']
        )

        # 6. El proceso concluye exitosamente
        db_trace.estado = "FINALIZADO"
        db.commit()
        auditor_agent.log_event(db, db_trace.cita_id, "Proceso Finalizado", "El flujo de agendamiento ha terminado con éxito.")

    elif intent == "necesita_asistencia":
        auditor_agent.log_event(db, db_trace.cita_id, "Consulta Paciente", f"El paciente pregunto: {request.message}")

        answer = rag_service.ask(request.message)
        db_trace.rag_answer = answer
        return db_trace

    db.refresh(db_trace)
    return db_trace