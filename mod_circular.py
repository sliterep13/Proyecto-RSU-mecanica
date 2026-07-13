import math


def momento_inercia_circular(diametro):
    """Calcula el momento de inercia de una sección circular."""
    if diametro <= 0:
        raise ValueError("El diámetro debe ser mayor que cero.")
    radio = diametro / 2
    return math.pi * radio ** 4 / 4


def momento_polar_inercia_circular(diametro):
    """Calcula el momento polar de inercia de una sección circular."""
    if diametro <= 0:
        raise ValueError("El diámetro debe ser mayor que cero.")
    radio = diametro / 2
    return math.pi * radio ** 4 / 2


def deformacion_barra_circular(fuerza, longitud, diametro, modulo_elasticidad):
    """Calcula la deformación axial de una barra circular."""
    if longitud <= 0 or diametro <= 0 or modulo_elasticidad <= 0:
        raise ValueError("La longitud, el diámetro y el módulo de elasticidad deben ser mayores que cero.")
    area = math.pi * (diametro / 2) ** 2
    return fuerza * longitud / (area * modulo_elasticidad)


def momento_torsion_barra_circular(diametro, esfuerzo_cortante):
    """Calcula el momento de torsión de una barra circular."""
    if diametro <= 0:
        raise ValueError("El diámetro debe ser mayor que cero.")
    radio = diametro / 2
    momento_polar = math.pi * radio ** 4 / 2
    return esfuerzo_cortante * momento_polar / radio
