import re 

def longitud(password):
    return len(password) >= 8

def tiene_mayuscula(password):
    return bool(re.search(r"[A-Z]", password))
    # Busca al menos una letra mayúscula


def tiene_numero(password):
    return bool(re.search(r"\d", password))
    # \d significa cualquier número


def tiene_simbolo(password):
    return bool(re.search(r"[!@#$%^&*()_\-+=\[\]{}|;:'\",.<>?/]", password))
    # Detecta si hay algún símbolo especial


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

    return resultados
