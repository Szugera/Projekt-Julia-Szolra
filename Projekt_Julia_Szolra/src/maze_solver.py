"""
BFS Maze Solver
Znajdowanie najkrótszej ścieżki w labiryncie za pomocą algorytmu BFS.
Autor: Julia Szołdra
"""

from collections import deque


def solve_maze(
    maze: list[list[int]],
    start: tuple[int, int],
    end: tuple[int, int],
) -> list[tuple[int, int]] | None:
    """
    Znajduje najkrótszą ścieżkę w labiryncie za pomocą algorytmu BFS.

    Args:
        maze: Labirynt jako lista list (0 = wolne pole, 1 = ściana)
        start: Współrzędne startowe (wiersz, kolumna)
        end: Współrzędne końcowe (wiersz, kolumna)

    Returns:
        Lista współrzędnych tworzących najkrótszą ścieżkę, lub None jeśli nie istnieje.
    """
    rows = len(maze)
    cols = len(maze[0])

    # Walidacja punktów startowego i końcowego
    for point, name in [(start, "start"), (end, "end")]:
        r, c = point
        if not (0 <= r < rows and 0 <= c < cols):
            raise ValueError(f"Punkt {name} ({r}, {c}) jest poza labiryntem.")
        if maze[r][c] == 1:
            raise ValueError(f"Punkt {name} ({r}, {c}) jest ścianą.")

    # Kolejka BFS: przechowuje (aktualna_pozycja, ścieżka_do_tej_pozycji)
    queue = deque()
    queue.append((start, [start]))

    # Zbiór odwiedzonych pól
    visited = {start}

    # Kierunki ruchu: góra, dół, lewo, prawo
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    while queue:
        (row, col), path = queue.popleft()

        # Cel osiągnięty
        if (row, col) == end:
            return path

        # Eksploracja sąsiadów
        for dr, dc in directions:
            new_row, new_col = row + dr, col + dc
            neighbor = (new_row, new_col)

            if (
                0 <= new_row < rows
                and 0 <= new_col < cols
                and maze[new_row][new_col] == 0
                and neighbor not in visited
            ):
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))

    # Brak ścieżki
    return None


def print_maze(
    maze: list[list[int]],
    path: list[tuple[int, int]] | None = None,
    start: tuple[int, int] | None = None,
    end: tuple[int, int] | None = None,
) -> None:
    """
    Wyświetla labirynt w terminalu z zaznaczoną ścieżką.

    Legenda:
        █  = ściana
        .  = wolne pole
        *  = ścieżka
        S  = start
        E  = cel
    """
    path_set = set(path) if path else set()

    for r, row in enumerate(maze):
        line = ""
        for c, cell in enumerate(row):
            pos = (r, c)
            if pos == start:
                line += " S"
            elif pos == end:
                line += " E"
            elif pos in path_set:
                line += " *"
            elif cell == 1:
                line += " █"
            else:
                line += " ."
        print(line)
