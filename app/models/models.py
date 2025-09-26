from datetime import datetime, timezone
from sqlalchemy import Column, Integer, String, Boolean, DateTime, JSON, Text
from sqlalchemy.dialects.postgresql import ARRAY
from ..core.database import Base

class ConfiguracionSistema(Base):
    __tablename__ = "configuracion_sistema"

    id = Column(Integer, primary_key=True, index=True)
    dias_antes_vencimiento_emo = Column(Integer, default=30)
    enviar_si_vacaciones = Column(Boolean, default=False)
    enviar_si_descanso_medico = Column(Boolean, default=False)
    emails_con_copia = Column(ARRAY(String), nullable=True)
    medios_notificacion = Column(ARRAY(String), default=["whatsapp", "email"])
    ultima_actualizacion = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc)
    )

class TrazabilidadCitas(Base):
    __tablename__ = "trazabilidad_citas"

    id = Column(Integer, primary_key=True, index=True)
    cita_id = Column(String, unique=True, index=True, nullable=False)
    paciente_id = Column(String, index=True, nullable=False)
    estado = Column(String, index=True)
    fecha_hora = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc)
    )
    detalle = Column(JSON) # Para guardar historial, preferencias, etc.
    fecha_propuesta_enviada = Column(DateTime, nullable=True)
    contador_recordatorios = Column(Integer, default=0)
    fecha_ultimo_recordatorio = Column(DateTime, nullable=True)

class LogsAuditoria(Base):
    __tablename__ = "logs_auditoria"

    id = Column(Integer, primary_key=True, index=True)
    tipo = Column(String, index=True)
    usuario = Column(String) # Puede ser 'sistema', 'agente_planificador', etc.
    descripcion = Column(Text)
    fecha_hora = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        index = True
    )