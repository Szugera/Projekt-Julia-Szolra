"""
test_maze.py – Testy jednostkowe klasy Maze.
"""

import pytest

from app.maze import Maze

SIMPLE_GRID = [
    [0, 1, 0],
    [0, 0, 0],
    [1, 0, 0],
]


class TestMazeValidation:
    def test_valid_maze_creates_ok(self):
        maze = Maze(SIMPLE_GRID, (0, 0), (2, 2))
        assert maze.rows == 3
        assert maze.cols == 3

    def test_start_on_wall_raises(self):
        with pytest.raises(ValueError, match="ścianie"):
            Maze(SIMPLE_GRID, (0, 1), (2, 2))

    def test_end_on_wall_raises(self):
        with pytest.raises(ValueError, match="ścianie"):
            Maze(SIMPLE_GRID, (0, 0), (2, 0))

    def test_start_out_of_bounds_raises(self):
        with pytest.raises(ValueError, match="granicami"):
            Maze(SIMPLE_GRID, (5, 0), (2, 2))

    def test_end_out_of_bounds_raises(self):
        with pytest.raises(ValueError, match="granicami"):
            Maze(SIMPLE_GRID, (0, 0), (0, 9))

    def test_invalid_cell_value_raises(self):
        bad_grid = [[0, 2], [0, 0]]
        with pytest.raises(ValueError, match="Niedozwolona"):
            Maze(bad_grid, (0, 0), (1, 1))
