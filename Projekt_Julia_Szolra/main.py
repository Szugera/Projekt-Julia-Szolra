"""
main.py – Demonstracja działania solvera BFS na przykładowych labiryntach.
Uruchomienie: uv run python main.py
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

from data.mazes import (
    MAZE_MEDIUM,
    MAZE_MEDIUM_END,
    MAZE_MEDIUM_START,
    MAZE_NO_PATH,
    MAZE_NO_PATH_END,
    MAZE_NO_PATH_START,
    MAZE_SIMPLE,
    MAZE_SIMPLE_END,
    MAZE_SIMPLE_START,
)
from src.maze_solver import print_maze, solve_maze


def run_example(name: str, maze, start, end) -> None:
    print(f"\n{'='*50}")
    print(f"Labirynt: {name}")
    print(f"Start: {start}  |  Cel: {end}")
    print(f"{'='*50}")

    path = solve_maze(maze, start, end)

    if path:
        print(f"✓ Znaleziono ścieżkę! Długość: {len(path)} kroków\n")
        print_maze(maze, path, start, end)
        print(f"\nKolejność pól: {path}")
    else:
        print("✗ Brak ścieżki – cel jest nieosiągalny.\n")
        print_maze(maze, None, start, end)


def main() -> None:
    print("BFS Maze Solver – Julia Szołdra")
    print("Znajdowanie najkrótszej ścieżki w labiryncie")

    run_example("Prosty 5x5", MAZE_SIMPLE, MAZE_SIMPLE_START, MAZE_SIMPLE_END)
    run_example("Średni 7x7 (wiele ścieżek)", MAZE_MEDIUM, MAZE_MEDIUM_START, MAZE_MEDIUM_END)
    run_example("Bez rozwiązania", MAZE_NO_PATH, MAZE_NO_PATH_START, MAZE_NO_PATH_END)


if __name__ == "__main__":
    main()
