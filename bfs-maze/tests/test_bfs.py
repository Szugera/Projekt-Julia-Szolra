"""
test_bfs.py – Testy jednostkowe algorytmu BFS.
"""

from app.bfs import bfs
from app.maze import Maze

SIMPLE = Maze(
    grid=[
        [0, 1, 0, 0, 0],
        [0, 1, 0, 1, 0],
        [0, 0, 0, 1, 0],
        [1, 1, 0, 0, 0],
        [0, 0, 0, 1, 0],
    ],
    start=(0, 0),
    end=(4, 4),
)

MEDIUM = Maze(
    grid=[
        [0, 0, 1, 0, 0, 0, 0],
        [1, 0, 1, 0, 1, 1, 0],
        [0, 0, 0, 0, 0, 1, 0],
        [0, 1, 1, 1, 0, 1, 0],
        [0, 0, 0, 1, 0, 0, 0],
        [1, 1, 0, 1, 1, 0, 1],
        [0, 0, 0, 0, 0, 0, 0],
    ],
    start=(0, 0),
    end=(6, 6),
)

NO_PATH = Maze(
    grid=[
        [0, 0, 0],
        [1, 1, 1],
        [0, 0, 0],
    ],
    start=(0, 0),
    end=(2, 2),
)


class TestBFS:
    def test_simple_finds_path(self):
        assert bfs(SIMPLE) is not None

    def test_simple_path_length(self):
        path = bfs(SIMPLE)
        assert len(path) == 9

    def test_simple_starts_and_ends_correctly(self):
        path = bfs(SIMPLE)
        assert path[0] == SIMPLE.start
        assert path[-1] == SIMPLE.end

    def test_no_path_returns_none(self):
        assert bfs(NO_PATH) is None

    def test_path_is_continuous(self):
        path = bfs(MEDIUM)
        assert path is not None
        for i in range(1, len(path)):
            r1, c1 = path[i - 1]
            r2, c2 = path[i]
            assert abs(r1 - r2) + abs(c1 - c2) == 1

    def test_path_avoids_walls(self):
        path = bfs(MEDIUM)
        assert path is not None
        for r, c in path:
            assert MEDIUM.grid[r][c] == 0

    def test_start_equals_end(self):
        maze = Maze([[0, 0], [0, 0]], (0, 0), (0, 0))
        assert bfs(maze) == [(0, 0)]
