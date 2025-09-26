# import datetime
# import zoneinfo

# # Hora actual en UTC
# ahora = datetime.datetime.now(datetime.timezone.utc)
# print("UTC:", ahora)

# # Convertir a hora de Perú
# hora_peru = ahora.astimezone(zoneinfo.ZoneInfo("America/Lima"))
# print("Hora Perú:", hora_peru)

class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

p = Persona("Pedro", 30)
print(p.__dict__)



