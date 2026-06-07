# Generador de Datos de Prueba

Pequeño proyecto de ejemplo (Ejercicio Avanzado 5) que genera usuarios
ficticios y los muestra en una tabla coloreada por consola.

## ¿Qué hace?

1. Le pregunta al usuario cuántos usuarios ficticios quiere generar.
2. Genera esa cantidad de usuarios con **nombre, email, dirección y trabajo**.
3. Los muestra en una **tabla coloreada** por consola.
4. Muestra un resumen con el total generado.

## Librerías de terceros usadas

- [Faker](https://faker.readthedocs.io/) → genera los datos ficticios.
- [Rich](https://rich.readthedocs.io/) → muestra la tabla coloreada.

## Cómo crear el entorno virtual e instalar las dependencias

```bash
# 1. Crear el entorno virtual
python -m venv .venv

# 2. Activarlo
#    Linux / Mac:
source .venv/bin/activate
#    Windows:
.venv\Scripts\activate

# 3. Instalar las dependencias
pip install -r requirements.txt
```

## Cómo ejecutarlo

```bash
python main.py
```

Cuando te pregunte, ingresá por ejemplo `5` y vas a ver la tabla con 5 usuarios.

## Detalles técnicos

- Manejo de errores con `try` / `except` (cantidad no numérica o negativa).
- Funciones documentadas con **docstrings**.
- **Anotación de tipos** en parámetros y valores de retorno.
- Código siguiendo **PEP8**.
