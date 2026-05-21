"""
bfs.py – Algorytm BFS do znajdowania najkrótszej ścieżki w labiryncie.
"""

from __future__ import annotations

from collections import deque

from app.maze import Maze


def bfs(maze: Maze) -> list[tuple[int, int]] | None:
    """
    Szuka najkrótszej ścieżki w labiryncie algorytmem BFS.

    BFS przeszukuje siatkę warstwami (najpierw wszystkie pola w odległości 1,
    potem 2, itd.), więc pierwsze trafienie w cel gwarantuje optymalną długość.

    Args:
        maze: Obiekt Maze z siatką, punktem start i end.

    Returns:
        Lista kroków (wiersz, kolumna) od startu do celu włącznie,
        lub None jeśli ścieżka nie istnieje.
    """
    start = maze.start
    end = maze.end

    # Kolejka przechowuje (aktualna pozycja, ścieżka do tej pozycji)
    queue: deque[tuple[tuple[int, int], list[tuple[int, int]]]] = deque()
    queue.append((start, [start]))

    visited: set[tuple[int, int]] = {start}

    # Kierunki: góra, dół, lewo, prawo
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    while queue:
        (row, col), path = queue.popleft()

        if (row, col) == end:
            return path

        for dr, dc in directions:
            nr, nc = row + dr, col + dc
            neighbor = (nr, nc)

            if (
                0 <= nr < maze.rows
                and 0 <= nc < maze.cols
                and maze.grid[nr][nc] == 0
                and neighbor not in visited
            ):
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))

    return None
