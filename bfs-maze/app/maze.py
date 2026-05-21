"""
maze.py – Klasa Maze: reprezentacja, walidacja i wyświetlanie labiryntu.

Konwencja:
    0 = wolne pole
    1 = ściana
"""

from __future__ import annotations


class Maze:
    """Reprezentuje labirynt jako siatkę 0/1 i przechowuje punkty start/end."""

    def __init__(
        self,
        grid: list[list[int]],
        start: tuple[int, int],
        end: tuple[int, int],
    ) -> None:
        self.grid = grid
        self.rows = len(grid)
        self.cols = len(grid[0]) if grid else 0
        self.start = start
        self.end = end
        self._validate()

    # ------------------------------------------------------------------
    # Walidacja
    # ------------------------------------------------------------------

    def _validate(self) -> None:
        if self.rows == 0 or self.cols == 0:
            raise ValueError("Labirynt nie może być pusty.")
        for r, row in enumerate(self.grid):
            if len(row) != self.cols:
                raise ValueError(f"Wiersz {r} ma inną długość niż wiersz 0.")
            for c, cell in enumerate(row):
                if cell not in (0, 1):
                    raise ValueError(
                        f"Niedozwolona wartość {cell!r} w pozycji ({r}, {c}). "
                        "Dozwolone: 0 lub 1."
                    )
        self._validate_point(self.start, "start")
        self._validate_point(self.end, "end")

    def _validate_point(self, point: tuple[int, int], name: str) -> None:
        r, c = point
        if not (0 <= r < self.rows and 0 <= c < self.cols):
            raise ValueError(
                f"Punkt '{name}' ({r}, {c}) jest poza granicami labiryntu "
                f"({self.rows}x{self.cols})."
            )
        if self.grid[r][c] == 1:
            raise ValueError(f"Punkt '{name}' ({r}, {c}) znajduje się na ścianie.")

    # ------------------------------------------------------------------
    # Fabryki
    # ------------------------------------------------------------------

    @classmethod
    def from_file(cls, path: str) -> Maze:
        """
        Wczytuje labirynt z pliku tekstowego.

        Format pliku:
            - pierwsza linia: wiersz startu, kolumna startu
            - druga linia: wiersz końca, kolumna końca
            - kolejne linie: wiersze siatki, wartości oddzielone spacjami (0/1)

        Przykład::

            0 0
            4 4
            0 1 0 0 0
            0 1 0 1 0
            0 0 0 1 0
            1 1 0 0 0
            0 0 0 1 0
        """
        with open(path, encoding="utf-8") as f:
            lines = [ln.rstrip() for ln in f if ln.strip()]

        if len(lines) < 3:
            raise ValueError("Plik musi zawierać co najmniej 3 linie (start, end, siatka).")

        start = tuple(int(x) for x in lines[0].split())
        end = tuple(int(x) for x in lines[1].split())

        if len(start) != 2 or len(end) != 2:
            raise ValueError("Linie start i end muszą zawierać dokładnie dwie liczby.")

        grid = [[int(x) for x in line.split()] for line in lines[2:]]
        return cls(grid, tuple(start), tuple(end))  # type: ignore[arg-type]

    # ------------------------------------------------------------------
    # Wyświetlanie
    # ------------------------------------------------------------------

    def display(self, path: list[tuple[int, int]] | None = None) -> None:
        """
        Wyświetla labirynt w terminalu.

        Legenda:
            S = start
            E = cel
            * = ścieżka
            █ = ściana
            . = wolne pole
        """
        path_set = set(path) if path else set()
        for r, row in enumerate(self.grid):
            line = ""
            for c, cell in enumerate(row):
                pos = (r, c)
                if pos == self.start:
                    line += " S"
                elif pos == self.end:
                    line += " E"
                elif pos in path_set:
                    line += " *"
                elif cell == 1:
                    line += " █"
                else:
                    line += " ."
            print(line)
