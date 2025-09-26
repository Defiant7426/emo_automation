from sqlalchemy.orm import Session
from ..models import models

def log_event(db: Session, cita_id: str, tipo_evento: str, descripcion: str):
    """
    Actúa como un notario, registrando cada evento significativo.
    """
    log_entry = models.LogsAuditoria(
        usuario="sistema", # O el nombre del agente específico
        tipo=tipo_evento,
        descripcion=f"Cita ID [{cita_id}]: {descripcion}"
    )
    db.add(log_entry)
    db.commit()