# BFS Maze Solver

Znajdowanie najkrótszej ścieżki w labiryncie za pomocą algorytmu BFS.

**Autor:** Julia Szołdra

---

## Opis problemu

Labirynt jest reprezentowany jako dwuwymiarowa siatka:
- `0` = wolne pole
- `1` = ściana

Celem jest znalezienie **najkrótszej ścieżki** od punktu startowego do punktu końcowego.  
Algorytm **BFS (Breadth-First Search)** gwarantuje optymalność – przeszukuje siatkę warstwami, więc pierwsze trafienie w cel oznacza minimalną liczbę kroków.

---

## Struktura projektu

```
bfs-maze/
├── app/
│   ├── __init__.py
│   ├── maze.py      ← klasa Maze: wczytywanie, walidacja, wyświetlanie
│   ├── bfs.py       ← algorytm BFS
│   └── main.py      ← CLI i wbudowane przykłady
├── tests/
│   ├── test_maze.py ← 6 testów jednostkowych
│   └── test_bfs.py  ← 7 testów jednostkowych
├── README.md
├── REPORT.md
└── pyproject.toml
```

---

## Uruchomienie

```bash
# Instalacja zależności dev
uv sync --group dev

# Demo (wbudowane przykłady)
uv run python -m app.main

# Z plikiem labiryntu
uv run python -m app.main <plik.txt>

# Testy
uv run pytest tests/ -v

# Linter
uv run ruff check .
```

---

## Format pliku labiryntu

```
0 0        ← wiersz i kolumna startu
4 4        ← wiersz i kolumna celu
0 1 0 0 0  ← siatka (0=wolne, 1=ściana)
0 1 0 1 0
0 0 0 1 0
1 1 0 0 0
0 0 0 1 0
```

---

## Przykładowe wyjście

```
 S  █  .  .  .
 *  █  .  █  .
 *  *  *  █  .
 █  █  *  *  *
 .  .  .  █  E

✓ Znaleziono ścieżkę! Długość: 9 kroków
```

| Symbol | Znaczenie      |
|--------|----------------|
| `S`    | Punkt startowy |
| `E`    | Punkt końcowy  |
| `*`    | Ścieżka        |
| `█`    | Ściana         |
| `.`    | Wolne pole     |
