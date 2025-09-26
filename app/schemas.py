from pydantic import BaseModel
from datetime import datetime

# --- Esquema para la solicitud de entrada ---
class ProcessStartRequest(BaseModel):
    paciente_id: str
    cita_id: str

# --- Esquema para las respuestas ---
class TrazabilidadResponse(BaseModel):
    id: int
    cita_id: str
    paciente_id: str
    estado: str
    fecha_hora: datetime
    rag_answer: str | None = None

    class Config:
        from_attributes = True 

class WhatsAppWebhookRequest(BaseModel):
    paciente_id: str # En la vida real sería el número de teléfono
    message: str