"""
main.py – CLI: python -m app.main <plik_labiryntu>

Jeśli plik nie zostanie podany, uruchamiane są wbudowane przykłady.
"""

from __future__ import annotations

import sys

from app.bfs import bfs
from app.maze import Maze

# ------------------------------------------------------------------
# Wbudowane przykłady (używane gdy nie podano pliku)
# ------------------------------------------------------------------

EXAMPLES: list[dict] = [
    {
        "name": "Prosty 5x5 (jedna ścieżka)",
        "grid": [
            [0, 1, 0, 0, 0],
            [0, 1, 0, 1, 0],
            [0, 0, 0, 1, 0],
            [1, 1, 0, 0, 0],
            [0, 0, 0, 1, 0],
        ],
        "start": (0, 0),
        "end": (4, 4),
    },
    {
        "name": "Średni 7x7 (wiele ścieżek)",
        "grid": [
            [0, 0, 1, 0, 0, 0, 0],
            [1, 0, 1, 0, 1, 1, 0],
            [0, 0, 0, 0, 0, 1, 0],
            [0, 1, 1, 1, 0, 1, 0],
            [0, 0, 0, 1, 0, 0, 0],
            [1, 1, 0, 1, 1, 0, 1],
            [0, 0, 0, 0, 0, 0, 0],
        ],
        "start": (0, 0),
        "end": (6, 6),
    },
    {
        "name": "Bez rozwiązania 3x3",
        "grid": [
            [0, 0, 0],
            [1, 1, 1],
            [0, 0, 0],
        ],
        "start": (0, 0),
        "end": (2, 2),
    },
]


def run_example(name: str, maze: Maze) -> None:
    print(f"\n{'='*52}")
    print(f"  {name}")
    print(f"  Start: {maze.start}  |  Cel: {maze.end}")
    print(f"{'='*52}")

    path = bfs(maze)

    if path:
        print(f"✓ Znaleziono ścieżkę! Długość: {len(path)} kroków\n")
        maze.display(path)
    else:
        print("✗ Brak ścieżki – cel jest nieosiągalny.\n")
        maze.display()


def main() -> None:
    if len(sys.argv) > 1:
        # Tryb plikowy
        filepath = sys.argv[1]
        try:
            maze = Maze.from_file(filepath)
        except (OSError, ValueError) as e:
            print(f"Błąd wczytywania pliku: {e}", file=sys.stderr)
            sys.exit(1)
        run_example(filepath, maze)
    else:
        # Tryb demo – wbudowane przykłady
        print("BFS Maze Solver – Julia Szołdra")
        print("Uruchomienie z plikiem: python -m app.main <plik.txt>")
        for ex in EXAMPLES:
            maze = Maze(ex["grid"], ex["start"], ex["end"])
            run_example(ex["name"], maze)


if __name__ == "__main__":
    main()
