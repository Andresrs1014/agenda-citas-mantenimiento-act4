# Agenda de citas (Act. 4 - Mantenimiento de software)
Proyecto pequeño en Python para practicar control de versiones con Git/GitHub.
## Historias de usuario
- HU-01: Como asistente quiero registrar una cita (paciente, fecha, hora) para llevar la agenda.
- HU-02: Como asistente quiero listar las citas de un día para organizar la jornada.
- HU-03: Como asistente quiero cancelar una cita para liberar el horario.
- HU-04: Como asistente quiero que no se registren dos citas a la misma hora para evitar choques.
- HU-05: Como asistente quiero guardar las citas en un archivo para no perderlas al cerrar.

## Uso
    python cli.py registrar "Ana Perez" 2026-11-30 08:00
    python cli.py listar 2026-11-30
    python cli.py cancelar 2026-11-30 08:00

## Pruebas
    python -m unittest test_agenda
