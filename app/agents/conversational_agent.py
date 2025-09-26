def interpret_response(message: str) -> str:
    """
    Procesa la respuesta del paciente para clasificar su intención.
    """
    msg = message.strip().upper()
    if msg in ["1", "CONFIRMAR", "SI"]:
        return "confirmar_propuesta"
    elif msg in ["2", "CAMBIAR", "EDITAR"]:
        return "editar_propuesta"
    else:
        return "necesita_asistencia"