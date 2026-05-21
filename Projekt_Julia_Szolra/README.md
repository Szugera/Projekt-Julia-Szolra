# BFS Maze Solver

Znajdowanie najkrótszej ścieżki w labiryncie za pomocą algorytmu BFS.

**Autor:** Julia Szołdra

---

## Opis projektu

Projekt implementuje algorytm **BFS (Breadth-First Search)** do wyznaczania najkrótszej ścieżki w labiryncie reprezentowanym jako lista list w Pythonie.

- `0` = wolne pole
- `1` = ściana

BFS gwarantuje znalezienie **najkrótszej ścieżki** (jeśli istnieje), ponieważ przeszukuje graf warstwami — najpierw wszystkich sąsiadów w odległości 1, potem 2, itd.

---

## Struktura projektu

```
bfs_maze/
├── main.py                    # Punkt wejścia – demo na przykładowych labiryntach
├── src/
│   └── maze_solver.py         # Implementacja algorytmu BFS + funkcja wizualizacji
├── data/
│   └── mazes.py               # Przykładowe labirynty
├── tests/
│   └── test_maze_solver.py    # Testy jednostkowe (pytest)
├── pyproject.toml             # Konfiguracja projektu (uv)
├── REPORT.md                  # Raport z eksperymentu
└── README.md
```

---

## Wymagania

- Python 3.11+
- [uv](https://docs.astral.sh/uv/) (menedżer środowiska)

---

## Instalacja i uruchomienie

```bash
# 1. Zainstaluj zależności dev (pytest, ruff)
uv sync --group dev

# 2. Uruchom demo
uv run python main.py

# 3. Uruchom testy
uv run pytest tests/ -v

# 4. Sprawdź jakość kodu (linter)
uv run ruff check .
```

---

## Użycie w kodzie

```python
from src.maze_solver import solve_maze, print_maze

maze = [
    [0, 1, 0, 0, 0],
    [0, 1, 0, 1, 0],
    [0, 0, 0, 1, 0],
    [1, 1, 0, 0, 0],
    [0, 0, 0, 1, 0],
]

path = solve_maze(maze, start=(0, 0), end=(4, 4))
print_maze(maze, path, start=(0, 0), end=(4, 4))
```

---

## Przykładowe wyjście

```
 S  █  .  .  .
 *  █  .  █  .
 *  *  *  █  .
 █  █  *  *  *
 .  .  .  █  E

Znaleziono ścieżkę! Długość: 9 kroków
```

---

## Legenda mapy

| Symbol | Znaczenie      |
|--------|----------------|
| `S`    | Punkt startowy |
| `E`    | Punkt końcowy  |
| `*`    | Ścieżka        |
| `█`    | Ściana         |
| `.`    | Wolne pole     |
