"""
Testy jednostkowe dla modułu maze_solver.
Uruchomienie: uv run pytest tests/
"""

import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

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
from src.maze_solver import solve_maze


class TestBFSBasic:
    def test_simple_maze_finds_path(self):
        path = solve_maze(MAZE_SIMPLE, MAZE_SIMPLE_START, MAZE_SIMPLE_END)
        assert path is not None

    def test_simple_maze_starts_at_start(self):
        path = solve_maze(MAZE_SIMPLE, MAZE_SIMPLE_START, MAZE_SIMPLE_END)
        assert path[0] == MAZE_SIMPLE_START

    def test_simple_maze_ends_at_end(self):
        path = solve_maze(MAZE_SIMPLE, MAZE_SIMPLE_START, MAZE_SIMPLE_END)
        assert path[-1] == MAZE_SIMPLE_END

    def test_simple_maze_path_length(self):
        # Znana najkrótsza ścieżka w MAZE_SIMPLE ma 9 kroków
        path = solve_maze(MAZE_SIMPLE, MAZE_SIMPLE_START, MAZE_SIMPLE_END)
        assert len(path) == 9

    def test_no_path_returns_none(self):
        path = solve_maze(MAZE_NO_PATH, MAZE_NO_PATH_START, MAZE_NO_PATH_END)
        assert path is None


class TestBFSOptimality:
    def test_medium_maze_finds_path(self):
        path = solve_maze(MAZE_MEDIUM, MAZE_MEDIUM_START, MAZE_MEDIUM_END)
        assert path is not None

    def test_medium_maze_path_is_shortest(self):
        # BFS zawsze zwraca najkrótszą ścieżkę – sprawdzamy optymalność
        path = solve_maze(MAZE_MEDIUM, MAZE_MEDIUM_START, MAZE_MEDIUM_END)
        assert path is not None
        assert len(path) == 13  # znana optymalna długość

    def test_path_is_continuous(self):
        """Każdy krok ścieżki musi sąsiadować z poprzednim (ruch o 1 pole)."""
        path = solve_maze(MAZE_MEDIUM, MAZE_MEDIUM_START, MAZE_MEDIUM_END)
        assert path is not None
        for i in range(1, len(path)):
            r1, c1 = path[i - 1]
            r2, c2 = path[i]
            assert abs(r1 - r2) + abs(c1 - c2) == 1, (
                f"Nieciągłość ścieżki między {path[i-1]} a {path[i]}"
            )

    def test_path_avoids_walls(self):
        """Żadne pole ścieżki nie może być ścianą."""
        path = solve_maze(MAZE_MEDIUM, MAZE_MEDIUM_START, MAZE_MEDIUM_END)
        assert path is not None
        for r, c in path:
            assert MAZE_MEDIUM[r][c] == 0, f"Ścieżka przechodzi przez ścianę na ({r}, {c})"


class TestBFSEdgeCases:
    def test_start_equals_end(self):
        maze = [[0, 0], [0, 0]]
        path = solve_maze(maze, (0, 0), (0, 0))
        assert path == [(0, 0)]

    def test_single_cell_maze(self):
        path = solve_maze([[0]], (0, 0), (0, 0))
        assert path == [(0, 0)]

    def test_start_out_of_bounds_raises(self):
        with pytest.raises(ValueError):
            solve_maze([[0, 0]], (5, 0), (0, 1))

    def test_start_on_wall_raises(self):
        with pytest.raises(ValueError):
            solve_maze([[1, 0]], (0, 0), (0, 1))

    def test_end_out_of_bounds_raises(self):
        with pytest.raises(ValueError):
            solve_maze([[0, 0]], (0, 0), (0, 9))

    def test_straight_corridor(self):
        maze = [[0, 0, 0, 0, 0]]
        path = solve_maze(maze, (0, 0), (0, 4))
        assert path == [(0, 0), (0, 1), (0, 2), (0, 3), (0, 4)]
