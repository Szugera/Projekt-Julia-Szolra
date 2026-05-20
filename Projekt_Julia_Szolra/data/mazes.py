"""
Przykładowe labirynty do testów.

Konwencja:
    0 = wolne pole
    1 = ściana
"""

# Prosty labirynt 5x5 (jedna ścieżka)
MAZE_SIMPLE: list[list[int]] = [
    [0, 1, 0, 0, 0],
    [0, 1, 0, 1, 0],
    [0, 0, 0, 1, 0],
    [1, 1, 0, 0, 0],
    [0, 0, 0, 1, 0],
]
MAZE_SIMPLE_START = (0, 0)
MAZE_SIMPLE_END = (4, 4)

# Labirynt 7x7 z wieloma ścieżkami (BFS znajdzie najkrótszą)
MAZE_MEDIUM: list[list[int]] = [
    [0, 0, 1, 0, 0, 0, 0],
    [1, 0, 1, 0, 1, 1, 0],
    [0, 0, 0, 0, 0, 1, 0],
    [0, 1, 1, 1, 0, 1, 0],
    [0, 0, 0, 1, 0, 0, 0],
    [1, 1, 0, 1, 1, 0, 1],
    [0, 0, 0, 0, 0, 0, 0],
]
MAZE_MEDIUM_START = (0, 0)
MAZE_MEDIUM_END = (6, 6)

# Labirynt bez rozwiązania
MAZE_NO_PATH: list[list[int]] = [
    [0, 0, 0],
    [1, 1, 1],
    [0, 0, 0],
]
MAZE_NO_PATH_START = (0, 0)
MAZE_NO_PATH_END = (2, 2)
