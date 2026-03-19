from math import floor
from random import randint

try:
    from ..common.conf import conf
except ImportError:
    from common.conf import conf

from .cell import Cell


class Board:
    """Game board."""

    def __init__(self, resolution, hue=1.0):
        """Construct."""
        self.resolution = resolution
        self.hue = hue
        self.conf = conf(__file__)
        self.cell_size = self.conf["board-size"] / resolution

        self.cells = []
        for x in range(int(self.resolution)):
            self.cells.append([])
            for y in range(int(self.resolution)):
                self.cells[-1].append(
                    Cell(x=x, y=y, size=self.cell_size, conf=self.conf, hue=self.hue)
                )

    def randomise(self):
        """Randomise ourself."""
        for row in self.cells:
            for member in row:
                member.state = randint(0, 1)

    def set_cell(self, x, y, state):
        """Set the stae of a cell."""
        self.cells[x][y].state = state

    def get_cell(self, x, y):
        """Get a cell."""
        return self.cells[x][y]

    def flattened(self):
        """As a single list."""
        flat = []
        for row in self.cells:
            flat.extend(row)

        return flat

    @classmethod
    def randomised(cls, resolution, hue=1.0):
        """Random board."""
        brd = Board(resolution=resolution, hue=hue)
        brd.randomise()

        return brd

    @classmethod
    def from_pattern(cls, resolution, pattern, hue=1.0):
        """From a pattern."""
        brd = Board(resolution=resolution, hue=hue)
        patterns_data = conf(__file__, "conf/patterns.json")
        pattern_data = patterns_data[pattern]

        x_offset = floor((resolution - len(pattern_data[0])) / 2)
        y_offset = floor((resolution - len(pattern_data)) / 2)

        for i in range(len(pattern_data)):
            for j in range(len(pattern_data[0])):
                brd.set_cell(
                    j + x_offset,
                    i + y_offset,
                    int(pattern_data[i][j]),
                )

        return brd
