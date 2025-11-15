import random

def create_board(size, n):
    """Genera un tablero cuadrado de tamaño 'size' con n entradas en 1."""
    if n >= size*size:
        return -1, "No es posible crear el tablero con estos valores."
    
    board = [[0] * size for _ in range(size)]

    for _ in range(0, n):
        col = random.randint(0, size - 1)
        row = random.randint(0, size - 1)
        if board[row][col] == 0:
            board[row][col] = 1
    return board

def print_board(board):
    for row in board:
        print(" ".join(str(x) for x in row))
    print("-" * (2 * len(board)))
    
def get_neighbors(n, i, j):
    """Devuelve los vecinos (i,j) válidos (arriba, abajo, izquierda, derecha y el propio)."""
    dirs = [(0,0), (1,0), (-1,0), (0,1), (0,-1)]
    neighbors = []
    for di, dj in dirs:
        ni = i + di
        nj = j + dj
        if 0 <= ni < n and 0 <= nj < n:
            neighbors.append((ni, nj))
    return neighbors


def build_system(board):
    """Construye el sistema A*x = b (mod 2)."""
    n = len(board)
    N = n * n
    A = [[0]*N for _ in range(N)]
    b = [board[i][j] for i in range(n) for j in range(n)]

    for i in range(n):
        for j in range(n):
            idx = i * n + j
            for (ni, nj) in get_neighbors(n, i, j):
                A[idx][ni * n + nj] = 1
    return A, b


def gauss_mod2(A, b):
    """Resuelve el sistema A*x = b (mod 2) mediante eliminación gaussiana binaria."""
    n = len(A)
    for i in range(n):
        if A[i][i] == 0:
            for k in range(i+1, n):
                if A[k][i] == 1:
                    A[i], A[k] = A[k], A[i]
                    b[i], b[k] = b[k], b[i]
                    break

        for j in range(i+1, n):
            if A[j][i] == 1:
                for k in range(i, n):
                    A[j][k] = (A[j][k] + A[i][k]) % 2
                b[j] = (b[j] + b[i]) % 2

    # Sustitución hacia atrás
    x = [0]*n
    for i in reversed(range(n)):
        suma = sum(A[i][j]*x[j] for j in range(i+1, n)) % 2
        x[i] = (b[i] + suma) % 2
    return x


def apply_solution(board, solution):
    """Aplica la secuencia de jugadas al tablero y muestra el cambio paso a paso."""
    n = len(board)
    final_board = [row[:] for row in board]

    print("Estado inicial:")
    print_board(final_board)

    for k, press in enumerate(solution):
        if press == 1:
            i, j = divmod(k, n)
            for ni, nj in get_neighbors(n, i, j):
                final_board[ni][nj] = (final_board[ni][nj] + 1) % 2
            print(f"Presionando luz ({i+1},{j+1}):")
            print_board(final_board)

    print("Estado final:")
    print_board(final_board)
    
    for row in final_board:
        if any(cell == 1 for cell in row):
            print("No se logró apagar todas las luces.")
            break
    
    
    return final_board


def solve_lights_out_game(board):
    A, b = build_system(board)
    solution = gauss_mod2(A, b)
    return solution


# ==== Utilidades de entrada interactiva ====
def _parse_vector_input(vec_str, size):
    """Convierte una entrada de usuario en un vector de 0/1 de longitud size*size.
    Acepta formatos: "0101...", "0 1 0 1", "0,1,0,1".
    Devuelve lista de int o None si es inválido.
    """
    total = size * size
    s = vec_str.strip()
    # Caso compacto solo con 0/1
    if all(ch in "01" for ch in s) and len(s) == total:
        return [int(ch) for ch in s]

    # Reemplazar comas por espacios y dividir
    s = s.replace(",", " ")
    parts = [p for p in s.split() if p != ""]
    try:
        nums = [int(p) for p in parts]
    except ValueError:
        return None
    if any(x not in (0, 1) for x in nums):
        return None
    if len(nums) != total:
        return None
    return nums


def _vector_to_board(size, vec):
    """Convierte un vector plano de 0/1 en una matriz size x size."""
    return [vec[i*size:(i+1)*size] for i in range(size)]


def build_board_interactively():
    """Pide al usuario construir el tablero de forma aleatoria o manual (vector)."""
    while True:
        try:
            size = int(input("Ingrese el tamaño del tablero (n para n x n): "))
            if size <= 0:
                print("El tamaño debe ser un entero positivo.")
                continue
            break
        except ValueError:
            print("Entrada inválida. Intente nuevamente.")

    print("Seleccione modo de creación de tablero:")
    print("  A) Aleatorio (especificando cantidad de 1s)")
    print("  M) Manual (ingresar vector de 0s y 1s de longitud", size*size, ")")
    mode = input("Ingrese A o M: ").strip().upper()

    if mode == "A":
        while True:
            try:
                n = int(input(f"Ingrese la cantidad de 1s (0 a {size*size - 1}): "))
                if 0 <= n < size*size:
                    break
                print("Valor fuera de rango.")
            except ValueError:
                print("Entrada inválida. Intente nuevamente.")
        board = create_board(size, n)
        if isinstance(board, tuple):
            # Caso de error de create_board
            raise ValueError(board[1])
        return board

    elif mode == "M":
        print("Ingrese el vector (ejemplos válidos):")
        print("  - Compacto: 0100110...")
        print("  - Separado por espacios: 0 1 0 0 1 ...")
        print("  - Separado por comas: 0,1,0,0,1,...")
        vec_str = input(f"Vector de longitud {size*size}: ")
        vec = _parse_vector_input(vec_str, size)
        if vec is None:
            raise ValueError("Vector inválido. Debe contener solo 0/1 y longitud exacta.")
        return _vector_to_board(size, vec)

    else:
        raise ValueError("Modo no reconocido. Use 'A' o 'M'.")


if __name__ == "__main__":
    try:
        board = build_board_interactively()
        print("Tablero inicial:")
        print_board(board)

        sol = solve_lights_out_game(board)
        print("Vector solución (1 = presionar):")
        print(sol)
        apply_solution(board, sol)
    except Exception as e:
        print("Error:", e)
        
        

    
    
