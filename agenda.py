import json
from pathlib import Path

ARCHIVO = Path("citas.json")


def cargar():
    return json.loads(ARCHIVO.read_text()) if ARCHIVO.exists() else []


def guardar(citas):
    ARCHIVO.write_text(json.dumps(citas, indent=2))


def registrar(paciente, fecha, hora):
    citas = cargar()
    if any(c["fecha"] == fecha and c["hora"] == hora for c in citas):
        raise ValueError("Horario ocupado")
    citas.append({"paciente": paciente, "fecha": fecha, "hora": hora})
    guardar(citas)


def listar(fecha):
    return sorted((c for c in cargar() if c["fecha"] == fecha), key=lambda c: c["hora"])


def cancelar(fecha, hora):
    citas = [c for c in cargar() if not (c["fecha"] == fecha and c["hora"] == hora)]
    guardar(citas)
