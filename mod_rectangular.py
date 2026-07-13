import math


def momento_inercia_rectangular(base, altura):
    """Calcula el momento de inercia de una sección rectangular."""
    if base <= 0 or altura <= 0:
        raise ValueError("La base y la altura deben ser mayores que cero.")
    return (base * altura ** 3) / 12


def esfuerzo_normal_rectangular(fuerza, base, altura):
    """Calcula el esfuerzo normal en una barra rectangular."""
    if base <= 0 or altura <= 0:
        raise ValueError("La base y la altura deben ser mayores que cero.")
    area = base * altura
    return fuerza / area
