# REPORT – BFS Maze Solver

**Autor:** Julia Szołdra

---

## Opis problemu

Celem projektu jest znalezienie najkrótszej ścieżki w labiryncie reprezentowanym jako dwuwymiarowa siatka liczb całkowitych (`0` = wolne pole, `1` = ściana). Algorytm otrzymuje punkt startowy i docelowy, a wynikiem jest sekwencja pól prowadząca od startu do celu przy minimalnej liczbie kroków.

---

## Opis danych

Labirynty są definiowane jako listy list w Pythonie lub wczytywane z plików tekstowych. Projekt zawiera trzy wbudowane przykłady:

| Labirynt | Rozmiar | Opis |
|----------|---------|------|
| Prosty | 5×5 | Jedna możliwa trasa |
| Średni | 7×7 | Wiele możliwych tras – BFS wybiera najkrótszą |
| Bez rozwiązania | 3×3 | Cel odcięty ścianą |

---

## Uzasadnienie wyboru algorytmu

**BFS** jest optymalny dla tego problemu, ponieważ:

1. **Gwarantuje najkrótszą ścieżkę** – przeszukuje graf warstwami, więc pierwsze trafienie w cel = minimalna liczba kroków.
2. **Prostota** – wymaga tylko kolejki FIFO i zbioru odwiedzonych pól, bez żadnej matematyki.
3. **Kompletność** – jeśli ścieżka istnieje, BFS ją znajdzie.
4. **Brak heurystyki** – w przeciwieństwie do A\* nie wymaga funkcji oceny odległości.

---

## Wyjaśnienie działania

```
Kolejka: [(start, [start])]
Odwiedzone: {start}

Dopóki kolejka nie jest pusta:
  1. Pobierz (pozycja, ścieżka) z przodu kolejki
  2. Jeśli pozycja == cel → zwróć ścieżkę  ✓
  3. Dla każdego sąsiada (góra/dół/lewo/prawo):
       jeśli w granicach AND nie jest ścianą AND nie odwiedzony:
           dodaj do odwiedzonych
           wstaw (sąsiad, ścieżka + [sąsiad]) do kolejki
Jeśli kolejka pusta → zwróć None  ✗
```

---

## Przeprowadzone testy

### test_maze.py (6 testów)
- poprawne tworzenie obiektu Maze
- wyjątek gdy start/end na ścianie
- wyjątek gdy start/end poza granicami
- wyjątek dla niedozwolonej wartości komórki

### test_bfs.py (7 testów)
- znalezienie ścieżki w labiryncie prostym
- optymalna długość ścieżki (9 kroków)
- poprawny punkt startowy i końcowy ścieżki
- zwrot `None` gdy brak ścieżki
- ciągłość ścieżki (każdy krok różni się o 1 pole)
- ścieżka nie przechodzi przez ściany
- start == end zwraca `[start]`

Wynik: **13/13 testów zaliczonych**

---

## Wyniki

| Labirynt | Wynik | Długość ścieżki |
|----------|-------|-----------------|
| Prosty 5×5 | ✓ znaleziono | 9 kroków |
| Średni 7×7 | ✓ znaleziono | 13 kroków |
| Bez rozwiązania | ✓ poprawnie None | — |

### Wizualizacja (labirynt prosty 5×5)

```
 S  █  .  .  .
 *  █  .  █  .
 *  *  *  █  .
 █  █  *  *  *
 .  .  .  █  E
```

---

## Wnioski

1. BFS poprawnie wyznacza najkrótszą ścieżkę we wszystkich przypadkach.
2. Algorytm poprawnie obsługuje brak rozwiązania (zwraca `None`).
3. Złożoność czasowa: **O(N·M)** dla siatki N×M — wydajny nawet dla dużych labiryntów.
4. Ograniczenie: BFS przechowuje całe ścieżki w kolejce. Dla bardzo dużych siatek lepiej przechowywać tylko poprzednika każdego pola i odtwarzać ścieżkę wstecz.
5. Dla labiryntów z różnymi kosztami przejścia między polami BFS nie byłby optymalny — należałoby użyć algorytmu Dijkstry lub A\*.
