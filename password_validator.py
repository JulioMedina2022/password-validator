import re  # CAMBIO: usamos expresiones regulares porque el ejercicio lo pedía


# CAMBIO: funciones simplificadas y pythonic
# Antes: if/else innecesario
# Ahora: retornamos directamente la condición

def longitud(password):
    return len(password) >= 8
    # CAMBIO: antes hacías if/else
    # Esto es más pythonic


def tiene_mayuscula(password):
    # CAMBIO: uso de regex para cumplir el requisito del ejercicio
    return bool(re.search(r"[A-Z]", password))
    # Busca al menos una letra mayúscula


def tiene_numero(password):
    return bool(re.search(r"\d", password))
    # \d significa cualquier número


def tiene_simbolo(password):
    return bool(re.search(r"[!@#$%^&*()_\-+=\[\]{}|;:'\",.<>?/]", password))
    # Detecta si hay algún símbolo especial


# CAMBIO IMPORTANTE: función central que ejecuta todas las validaciones
def validar_password(password):

    validaciones = {
        "Longitud mínima (8)": longitud,
        "Tiene mayúscula": tiene_mayuscula,
        "Tiene número": tiene_numero,
        "Tiene símbolo": tiene_simbolo
    }

    resultados = {}

    for nombre, funcion in validaciones.items():
        resultados[nombre] = funcion(password)
        # CAMBIO: ejecutamos cada función automáticamente

    return resultados
