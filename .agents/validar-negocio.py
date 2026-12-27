
import json
import re
import sys


def validar_codigo(codigo):
    reglas = [
        (
            r"catch\s*\([^)]*\)\s*\{\s*\}",
            "Bloque catch vacio detectado."
        ),
        (
            r"throw\s+new\s+Exception\s*\(",
            "No se permite lanzar Exception generica."
        ),
        (
            r"catch\s*\(\s*(?:Throwable|Error)\s+\w+\s*\)",
            "No se permite capturar Throwable ni Error."
        )
    ]

    for patron, mensaje in reglas:
        if re.search(patron, codigo):
            return mensaje

    return None


def main():
    try:
        entrada = json.load(sys.stdin)

        llamada = entrada.get("toolCall", {})
        nombre = llamada.get("name", "")
        argumentos = llamada.get("args", {})

        ruta = argumentos.get("path", "")

        if not ruta.lower().endswith(".java"):
            print(json.dumps({
                "decision": "allow",
                "reason": "El archivo no es Java."
            }))
            return

        if nombre not in ("edit_file", "write_file"):
            print(json.dumps({
                "decision": "allow",
                "reason": "Herramienta fuera de las operaciones evaluadas."
            }))
            return

        codigo = (
            argumentos.get("replacement", "")
            or argumentos.get("content", "")
        )

        error = validar_codigo(codigo)

        if error:
            print(json.dumps({
                "decision": "deny",
                "reason": error
            }))
        else:
            print(json.dumps({
                "decision": "allow",
                "reason": "Codigo Java cumple las reglas de excepciones."
            }))

    except Exception as error:
        print(json.dumps({
            "decision": "deny",
            "reason": "No se pudo validar la operacion: " + str(error)
        }))


if __name__ == "__main__":
    main()
