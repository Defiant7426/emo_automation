def send_final_confirmation(email: str, sms: str, details: dict):
    """
    Simula el envío de la confirmación final por Email y SMS.
    """
    email_msg = (
        f"--- SIMULACIÓN DE EMAIL ---\n"
        f"Para: {email}\n"
        f"Asunto: Cita EMO Confirmada\n"
        f"Su cita ha sido agendada con éxito para el {details['fecha_hora']} en {details['sede']}.\n"
        f"---------------------------"
    )
    sms_msg = (
        f"--- SIMULACIÓN DE SMS ---\n"
        f"Para: {sms}\n"
        f"Su cita EMO ha sido confirmada para {details['fecha_hora']}.\n"
        f"-------------------------"
    )
    print(email_msg)
    print(sms_msg)
    return {"status": "success"}