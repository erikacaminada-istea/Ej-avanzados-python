def pedir_dato(mensaje: str, tipo_esperado: type) -> int | float | str:
    """
    Solicita un dato al usuario hasta que ingrese un valor válido
    según el tipo esperado.

    Args:
        mensaje: Texto que se muestra al usuario.
        tipo_esperado: Tipo de dato esperado, por ejemplo int, float o str.

    Returns:
        El dato ingresado convertido al tipo esperado.
    """

    while True:
        dato = input(mensaje)

        try:
            if tipo_esperado == int:
                return int(dato)

            if tipo_esperado == float:
                return float(dato)

            if tipo_esperado == str:
                if dato.strip():
                    return dato
                print("El texto no puede estar vacío.")
                continue

            print("Tipo de dato no soportado.")
            return dato

        except ValueError:
            print(f"Error: debe ingresar un valor de tipo {tipo_esperado.__name__}.")