import math
from mod_menu import mostrar_menu
from mod_rectangular import momento_inercia_rectangular, esfuerzo_normal_rectangular
from mod_circular import (
    momento_inercia_circular,
    momento_polar_inercia_circular,
    deformacion_barra_circular,
    momento_torsion_barra_circular,
)


def leer_valor_positivo(mensaje):
    while True:
        try:
            valor = float(input(mensaje))
        except ValueError:
            print("Entrada inválida. Ingrese un número válido.")
            continue

        if valor <= 0:
            print("La medida debe ser mayor que cero. Intente nuevamente.")
            continue

        return valor


def leer_valor_real(mensaje):
    while True:
        try:
            return float(input(mensaje))
        except ValueError:
            print("Entrada inválida. Ingrese un número válido.")


def main():
    while True:
        opcion = mostrar_menu()

        if opcion == "1":
            base = leer_valor_positivo("Ingrese la base de la sección rectangular(mm): ")
            altura = leer_valor_positivo("Ingrese la altura de la sección rectangular(mm): ")
            resultado = momento_inercia_rectangular(base, altura)
            print(f"El momento de inercia es: {resultado:.4f}")

        elif opcion == "2":
            diametro = leer_valor_positivo("Ingrese el diámetro de la sección circular(mm): ")
            resultado = momento_inercia_circular(diametro)
            print(f"El momento de inercia es: {resultado:.4f}")

        elif opcion == "3":
            diametro = leer_valor_positivo("Ingrese el diámetro de la sección circular(mm): ")
            resultado = momento_polar_inercia_circular(diametro)
            print(f"El momento polar de inercia es: {resultado:.4f}")

        elif opcion == "4":
            fuerza = leer_valor_real("Ingrese la fuerza aplicada(N): ")
            base = leer_valor_positivo("Ingrese la base de la barra rectangular(mm): ")
            altura = leer_valor_positivo("Ingrese la altura de la barra rectangular(mm): ")
            resultado = esfuerzo_normal_rectangular(fuerza, base, altura)
            print(f"El esfuerzo normal es: {resultado:.4f}")

        elif opcion == "5":
            fuerza = leer_valor_real("Ingrese la fuerza aplicada(N): ")
            longitud = leer_valor_positivo("Ingrese la longitud de la barra(mm): ")
            diametro = leer_valor_positivo("Ingrese el diámetro de la barra(mm): ")
            modulo_elasticidad = leer_valor_positivo("Ingrese el módulo de elasticidad(mm): ")
            resultado = deformacion_barra_circular(fuerza, longitud, diametro, modulo_elasticidad)
            print(f"La deformación es: {resultado:.4f}")

        elif opcion == "6":
            diametro = leer_valor_positivo("Ingrese el diámetro de la barra circular(mm): ")
            esfuerzo_cortante = leer_valor_real("Ingrese el esfuerzo cortante(Mpa): ")
            resultado = momento_torsion_barra_circular(diametro, esfuerzo_cortante)
            print(f"El momento de torsión es: {resultado:.4f}")

        elif opcion == "0":
            print("Saliendo del programa...")
            break

        else:
            print("Opción no válida. Intente nuevamente.")

        print("\n")


if __name__ == "__main__":
    main()
