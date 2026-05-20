# REPORT – BFS Maze Solver

**Autor:** Julia Szołdra

---

## Opis problemu

Celem projektu jest znalezienie **najkrótszej ścieżki w labiryncie** reprezentowanym jako dwuwymiarowa siatka. Labirynt jest listą list w Pythonie, gdzie:

- `0` oznacza wolne pole (można przez nie przejść),
- `1` oznacza ścianę (niedostępne).

Algorytm otrzymuje punkt startowy i punkt docelowy, a jego zadaniem jest wyznaczenie sekwencji pól prowadzącej od startu do celu przy minimalnej liczbie kroków.

---

## Opis danych

Dane są generowane ręcznie jako listy list — nie wymagają zewnętrznych zbiorów danych. Projekt zawiera trzy przykładowe labirynty:

| Labirynt | Rozmiar | Opis |
|----------|---------|------|
| `MAZE_SIMPLE` | 5×5 | Jedna ścieżka, prosta trasa |
| `MAZE_MEDIUM` | 7×7 | Wiele możliwych tras, BFS wybiera najkrótszą |
| `MAZE_NO_PATH` | 3×3 | Cel odcięty ścianą – brak rozwiązania |

---

## Uzasadnienie wyboru algorytmu

**BFS (Breadth-First Search)** jest idealny do tego problemu z kilku powodów:

1. **Gwarantuje optymalność** – przeszukuje graf warstwami (najpierw wszystkie pola w odległości 1, potem 2, itd.), więc pierwszy znaleziony cel jest osiągnięty po minimalnej liczbie kroków.
2. **Prostota implementacji** – wymaga jedynie kolejki FIFO i zbioru odwiedzonych pól.
3. **Kompletność** – jeśli ścieżka istnieje, BFS ją znajdzie.
4. **Brak matematyki** – w przeciwieństwie do A*, BFS nie wymaga funkcji heurystycznej.

---

## Wyjaśnienie działania metody

```
Kolejka: [(start, [start])]
Odwiedzone: {start}

Pętla:
  1. Pobierz z kolejki (pozycja, ścieżka)
  2. Jeśli pozycja == cel → zwróć ścieżkę
  3. Dla każdego sąsiada (góra/dół/lewo/prawo):
       - Jeśli sąsiad jest w granicach, nie jest ścianą i nie był odwiedzony:
           dodaj do odwiedzonych
           wstaw (sąsiad, ścieżka + [sąsiad]) do kolejki
  4. Jeśli kolejka pusta → zwróć None (brak ścieżki)
```

Kluczowa właściwość: każda ścieżka w kolejce ma tę samą lub większą długość niż ścieżki ją poprzedzające, więc pierwsze trafienie w cel = najkrótsza ścieżka.

---

## Przeprowadzone testy

Testy jednostkowe (`pytest`) obejmują:

- `test_simple_maze_finds_path` – czy algorytm w ogóle znajduje ścieżkę
- `test_simple_maze_path_length` – czy długość ścieżki jest optymalna (9 kroków)
- `test_no_path_returns_none` – obsługa przypadku bez rozwiązania
- `test_path_is_continuous` – każdy krok różni się o dokładnie 1 pole
- `test_path_avoids_walls` – ścieżka nie przechodzi przez ściany
- `test_start_equals_end` – start = cel → ścieżka = [start]
- `test_start_on_wall_raises` – walidacja wejścia (start na ścianie)
- Przypadki brzegowe: labirynt 1×1, korytarz prosty, punkty poza granicami

Wszystkie testy zaliczone (`pytest tests/ -v` → 12/12 ✓).

---

## Wyniki

| Labirynt | Wynik | Długość ścieżki |
|----------|-------|-----------------|
| MAZE_SIMPLE (5×5) | ✓ znaleziono | 9 kroków |
| MAZE_MEDIUM (7×7) | ✓ znaleziono | 13 kroków |
| MAZE_NO_PATH (3×3) | ✓ brak ścieżki (None) | – |

### Wizualizacja MAZE_SIMPLE

```
 S  █  .  .  .
 *  █  .  █  .
 *  *  *  █  .
 █  █  *  *  *
 .  .  .  █  E
```

### Wizualizacja MAZE_MEDIUM

```
 S  *  █  .  .  .  .
 █  *  █  .  █  █  .
 .  *  *  *  *  █  .
 .  █  █  █  *  █  .
 .  .  .  █  *  *  *
 █  █  .  █  █  *  █
 .  .  .  .  .  *  E
```

---

## Wnioski

1. BFS poprawnie wyznacza **najkrótszą ścieżkę** we wszystkich testowanych przypadkach.
2. Algorytm poprawnie zwraca `None` gdy cel jest nieosiągalny — co jest istotną właściwością dla zastosowań praktycznych.
3. Złożoność czasowa wynosi **O(V + E)** gdzie V = liczba pól, E = liczba krawędzi (sąsiedztw). Dla siatki N×M to O(N·M) — algorytm jest wydajny nawet dla dużych labiryntów.
4. Głównym ograniczeniem BFS jest **pamięć** — przechowuje wszystkie znalezione ścieżki w kolejce, co przy bardzo dużych labiryntach może być kosztowne. Alternatywą byłoby przechowywanie tylko poprzednika każdego pola i odtwarzanie ścieżki wstecz.
5. Dla labiryntów z wagami krawędzi (np. różne koszty terenu) BFS nie jest optymalny — należałoby użyć algorytmu Dijkstry lub A*.
