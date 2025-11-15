# Lights Out Game — Álgebra Aplicada

Programa en Python que resuelve el juego "Lights Out" usando álgebra lineal en módulo 2. Permite crear el tablero de forma aleatoria o ingresarlo manualmente como vector de 0/1 y muestra la secuencia de jugadas para apagar todas las luces.

## Requisitos

- Python 3.8 o superior.
- No requiere dependencias externas.

## Clonar el repositorio

En Windows (cmd) seguir los siguientes pasos:

```cmd
git clone https://github.com/mguedez/lights_out_game-algebra-aplicada.git
cd lights_out_game-algebra-aplicada
```

Si no tienes Git instalado, puedes descargar el ZIP desde GitHub y descomprimirlo, luego abrir una consola en la carpeta del proyecto.

## Ejecutar

Desde la carpeta del proyecto:

```cmd
python app.py
```

Si tu sistema usa el lanzador de Python en Windows, también puedes:

```cmd
py -3 app.py
```

## Uso interactivo

Al ejecutar el programa, se te pedirá:

- El tamaño `n` del tablero (se crea un tablero `n x n`).
- El modo de creación:
  - `A` Aleatorio: especificas cuántas celdas con 1 deseas (`n` entre 0 y `n*n - 1`).
  - `M` Manual: ingresas un vector de 0/1 de longitud exacta `n*n`.

Formatos válidos para el vector manual:

- Compacto: `010011001` (sin espacios, longitud `n*n`).
- Separado por espacios: `0 1 0 0 1 1 0 0 1`.
- Separado por comas: `0,1,0,0,1,1,0,0,1`.

El programa:

- Imprime el tablero inicial.
- Calcula el vector solución (qué celdas presionar, 1 = presionar).
- Aplica y muestra paso a paso el estado del tablero hasta el final.

## Estructura del proyecto

- `app.py`: lógica del juego, construcción del sistema lineal y flujo interactivo.

## Problemas comunes

- "python no se reconoce": asegúrate de que Python esté en tu PATH o usa `py -3`.
- Error al ingresar el vector: verifica que tenga exactamente `n*n` valores y solo contenga 0/1.
