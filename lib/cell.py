try:
    from ..pikesley.rgb_from_hue.rgb_from_hue import rgb_from_hue
    from .conf import conf

except ImportError:
    from lib.conf import conf
    from pikesley.rgb_from_hue.rgb_from_hue import rgb_from_hue


class Cell:
    """A Cell."""

    def __init__(self, x, y, size, hue=1):
        """Construct."""
        self.hue = hue
        self.x = x
        self.y = y
        self.name = f"({x}, {y})"
        self.size = size
        self.size_offset = self.size * 0.1
        self.state = 0

    def draw(self, ctx):
        """Draw."""
        if self.state == 1:
            ctx.translate(
                -(conf["board-size"] / 2) + self.x * self.size,
                -(conf["board-size"] / 2) + self.y * self.size,
            )

            ctx.rgb(*rgb_from_hue(self.hue))
            ctx.round_rectangle(
                0 + self.size_offset,
                0 + self.size_offset,
                self.size - self.size_offset,
                self.size - self.size_offset,
                self.size_offset,
            )
            ctx.fill()

    def neighbours(self, board):
        """Find our neighbours."""
        neighbourhood = []
        for i in [-1, 0, 1]:
            for j in [-1, 0, 1]:
                column = (self.x + i + board.resolution) % board.resolution
                row = (self.y + j + board.resolution) % board.resolution
                candidate = board.get_cell(column, row)
                if candidate != self:
                    neighbourhood.append(candidate)

        return neighbourhood

    def neighbour_sum(self, board):
        """Sum our neighbours."""
        return sum(cell.state for cell in self.neighbours(board))
