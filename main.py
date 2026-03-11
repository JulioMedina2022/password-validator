from password_validator import validar_password

def main(tests):

    for password in tests:
        print(f"\nValidando contraseña: {password}")
        resultados = validar_password(password)
        for regla, resultado in resultados.items():
            if resultado:
                print(f" (Verdadero) {regla}")
            else:
                print(f" (Falso) {regla}")

        salir = input("Escriba 0 para salir o Enter para continuar: ")

        if salir == "0":
            print("Programa terminado.")
            break

