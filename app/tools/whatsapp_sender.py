def send_proposal_whatsapp(numero: str, propuesta: dict):
    """
    Simula el envío de la propuesta inicial por WhatsApp.
    En una implementación real, aquí iría el código para llamar a la API de Twilio/Meta.
    """
    mensaje = (
        f"--- SIMULACIÓN DE WHATSAPP ---\n"
        f"Para: {numero}\n"
        f"Hola, tienes una propuesta de cita para tu EMO:\n"
        f"  - Sede: {propuesta['sede']}\n"
        f"  - Fecha y Hora: {propuesta['fecha_hora']}\n"
        f"Responde:\n"
        f"  1. CONFIRMAR\n"
        f"  2. CAMBIAR CITA\n"
        f"  3. AYUDA\n"
        f"------------------------------"
    )
    print(mensaje)
    return {"status": "success", "message_sid": "fake_message_id"}