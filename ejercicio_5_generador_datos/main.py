"""Generador de datos de prueba.

Genera una cantidad de usuarios ficticios usando Faker y los muestra en una
tabla coloreada por consola con Rich.

Ejecución:
    python main.py
"""

from faker import Faker
from rich.console import Console
from rich.table import Table


def generar_usuarios(cantidad: int) -> list[dict[str, str]]:
    """Genera una lista de usuarios ficticios.

    Args:
        cantidad: Cantidad de usuarios a generar. Debe ser mayor que cero.

    Returns:
        Una lista de diccionarios, cada uno con los datos de un usuario
        (nombre, email, direccion y trabajo).

    Raises:
        ValueError: Si la cantidad es menor o igual a cero.
    """
    if cantidad <= 0:
        raise ValueError("La cantidad debe ser un número mayor que cero.")

    fake = Faker("es_ES")
    usuarios: list[dict[str, str]] = []

    for _ in range(cantidad):
        usuarios.append(
            {
                "nombre": fake.name(),
                "email": fake.email(),
                "direccion": fake.address().replace("\n", ", "),
                "trabajo": fake.job(),
            }
        )

    return usuarios


def mostrar_tabla(usuarios: list[dict[str, str]]) -> None:
    """Muestra una lista de usuarios en una tabla coloreada por consola.

    Args:
        usuarios: Lista de diccionarios con los datos de cada usuario.
    """
    consola = Console()
    tabla = Table(title="👤 Usuarios de prueba generados")

    tabla.add_column("#", justify="right", style="cyan", no_wrap=True)
    tabla.add_column("Nombre", style="green")
    tabla.add_column("Email", style="magenta")
    tabla.add_column("Dirección", style="yellow")
    tabla.add_column("Trabajo", style="blue")

    for numero, usuario in enumerate(usuarios, start=1):
        tabla.add_row(
            str(numero),
            usuario["nombre"],
            usuario["email"],
            usuario["direccion"],
            usuario["trabajo"],
        )

    consola.print(tabla)
    consola.print(f"\n✅ Se generaron [bold]{len(usuarios)}[/bold] usuarios.\n")


def pedir_cantidad() -> int:
    """Le pide al usuario la cantidad de usuarios a generar.

    Returns:
        La cantidad ingresada por el usuario como número entero.

    Raises:
        ValueError: Si lo ingresado no es un número entero válido.
    """
    entrada = input("¿Cuántos usuarios querés generar?: ")
    return int(entrada)


def main() -> None:
    """Punto de entrada del programa."""
    try:
        cantidad = pedir_cantidad()
        usuarios = generar_usuarios(cantidad)
        mostrar_tabla(usuarios)
    except ValueError as error:
        print(f"❌ Entrada inválida: {error}")
    except Exception as error:  # noqa: BLE001 - red de seguridad para el ejemplo
        print(f"❌ Ocurrió un error inesperado: {error}")


if __name__ == "__main__":
    main()
