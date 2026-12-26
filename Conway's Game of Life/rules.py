class Rules:

    def __init__(self):
        self.generation = 0

    def rule_check(self, live_cells):
        cells = set()
        candidates = set()

        for (row, col) in live_cells:
            for dr in (-1, 0, 1):
                for dc in (-1, 0, 1):
                    candidates.add((row + dr, col + dc))

        for (row, col) in candidates:
            living_neighbours = 0

            for dr in (-1, 0, 1):
                for dc in (-1, 0, 1):
                    if dr == 0 and dc == 0:
                        continue
                    if (row + dr, col + dc) in live_cells:
                        living_neighbours += 1

            if (row, col) in live_cells:
                if living_neighbours in (2, 3):
                    cells.add((row, col))
            elif living_neighbours == 3:
                cells.add((row, col))

        self.generation += 1
        return cells
