import sys

import agenda


def main(argv):
    if len(argv) >= 5 and argv[1] == "registrar":
        agenda.registrar(argv[2], argv[3], argv[4])
        print("Cita registrada")
    elif len(argv) == 3 and argv[1] == "listar":
        for c in agenda.listar(argv[2]):
            print(c["hora"], c["paciente"])
    elif len(argv) == 4 and argv[1] == "cancelar":
        agenda.cancelar(argv[2], argv[3])
        print("Cita cancelada")
    else:
        print("Uso: cli.py registrar|listar|cancelar ...")


if __name__ == "__main__":
    main(sys.argv)
