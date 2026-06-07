from EriFunctions import pedir_dato
import requests
from tabulate import tabulate


def obtener_cotizaciones() -> list[dict]:
    """
    Consulta la API de cotizaciones del dólar.

    Returns:
        Una lista de diccionarios con las cotizaciones disponibles.
    """

    url = "https://dolarapi.com/v1/dolares"

    try:
        respuesta = requests.get(url, timeout=10)
        respuesta.raise_for_status()
        return respuesta.json()

    except requests.exceptions.ConnectionError:
        print("Error: no se pudo conectar con la API.")
    except requests.exceptions.Timeout:
        print("Error: la API tardó demasiado en responder.")
    except requests.exceptions.HTTPError:
        print("Error: la API respondió con un código de error.")
    except requests.exceptions.RequestException:
        print("Error: ocurrió un problema al consultar la API.")
    except ValueError:
        print("Error: la respuesta de la API no tiene formato JSON válido.")

    return []


def buscar_cotizacion(cotizaciones: list[dict], casa: str) -> dict | None:
    """
    Busca una cotización por el campo 'casa'.

    Args:
        cotizaciones: Lista de cotizaciones.
        casa: Tipo de dólar buscado.

    Returns:
        La cotización encontrada o None.
    """

    for cotizacion in cotizaciones:
        if cotizacion.get("casa") == casa:
            return cotizacion

    return None


def mostrar_tabla_conversion(
    monto_ars: float,
    dolar_oficial: dict,
    dolar_blue: dict
) -> None:
    """
    Muestra una tabla con las cotizaciones y el total convertido.

    Args:
        monto_ars: Monto ingresado en pesos argentinos.
        dolar_oficial: Diccionario con los datos del dólar oficial.
        dolar_blue: Diccionario con los datos del dólar blue.
    """

    tabla = []

    for dolar in [dolar_oficial, dolar_blue]:
        nombre = dolar.get("nombre", "Sin nombre")
        compra = dolar.get("compra")
        venta = dolar.get("venta")

        if compra is None or venta is None:
            print(f"Error: faltan datos para la cotización {nombre}.")
            continue

        total_convertido = monto_ars / venta

        tabla.append([
            nombre,
            f"${compra:.2f}",
            f"${venta:.2f}",
            f"{total_convertido:.2f} USD"
        ])

    encabezados = ["Nombre", "Compra", "Venta", "Total convertido"]

    print(tabulate(tabla, headers=encabezados, tablefmt="grid"))


pesos_argentinos = pedir_dato(
    "Ingrese un monto en pesos Argentinos: ",
    tipo_esperado=float
)

cotizaciones = obtener_cotizaciones()

if not cotizaciones:
    print("No se pudieron obtener las cotizaciones.")
else:
    dolar_oficial = buscar_cotizacion(cotizaciones, "oficial")
    dolar_blue = buscar_cotizacion(cotizaciones, "blue")

    if dolar_oficial is None:
        print("Error: no se encontró la cotización del dólar oficial.")

    elif dolar_blue is None:
        print("Error: no se encontró la cotización del dólar blue.")

    else:
        mostrar_tabla_conversion(
            pesos_argentinos,
            dolar_oficial,
            dolar_blue
        )