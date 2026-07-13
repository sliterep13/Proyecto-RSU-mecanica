def mostrar_menu():
    """Muestra el menú principal y devuelve la opción elegida."""
    opciones = [
        "1. CALCULAR MOMENTO INERCIA SECCION RECTANGULAR",
        "2. CALCULAR EL MOMENTO DE INERCIA SECCION CIRCULAR",
        "3. CALCULAR EL MOMENTO POLAR DE INERCIA DE UNA SECCION CIRCULAR",
        "4. CALCULAR EL ESFUERZO NORMAL DE UNA BARRA RECTANGULAR",
        "5. CALCULAR LA DEFORMACION DE UNA BARRA CIRCULAR",
        "6. CALCULAR MOMENTO DE TORSION DE UNA BARRA CIRCULAR",
        "0. SALIR"
    ]
    print("MENU")
    for opcion in opciones:
        print(opcion)
    return input("Seleccione una opción: ").strip()
