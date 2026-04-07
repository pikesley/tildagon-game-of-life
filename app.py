from random import random

from events.input import BUTTON_TYPES, Buttons
from system.eventbus import eventbus
from system.patterndisplay.events import PatternDisable
from tildagonos import tildagonos

import app

from .common.background import Background
from .common.conf import conf
from .common.gamma import gamma_corrections
from .common.rgb_from_hue import rgb_from_hue
from .lib.board import Board

# from .lib.patterns_conf import patterns_data


class GameOfLife(app.App):
    """GameOfLife."""

    def __init__(self):
        """Construct."""
        eventbus.emit(PatternDisable())
        self.button_states = Buttons(self)
        self.conf = conf(__file__)
        self.resolution = self.conf["resolution"]["default"]
        patterns_data = conf(__file__, "conf/patterns.json")
        self.patterns = list(patterns_data.keys())
        self.patterns_index = 0
        self.randomise()
        self.board_total = 0
        self.running_totals = [self.board_total * 1]
        self.static_cycles = 10  # how many static cycles to allow before we restart
        self.mode = "RANDOM"

    def randomise(self):
        """Start with random board."""
        self.hue = random()
        self.board = Board.randomised(resolution=self.resolution, hue=self.hue)
        self.mode = "RANDOM"

    def next_pattern(self):
        """Bump pattern."""
        self.patterns_index = (self.patterns_index + 1) % len(self.patterns)
        self.hue = random()
        self.from_pattern()

    def from_pattern(self):
        """Start with pattern."""
        self.board = Board.from_pattern(
            resolution=self.resolution,
            pattern=self.patterns[self.patterns_index],
            hue=self.hue,
        )
        self.mode = "PATTERN"

    def bump_resolution(self, direction):
        """Bump res."""
        if direction == "up":
            self.resolution += 1
        if direction == "down" and self.resolution > self.conf["resolution"]["minimum"]:
            self.resolution -= 1

        if self.mode == "RANDOM":
            self.randomise()
        if self.mode == "PATTERN":
            self.from_pattern()

    def update(self, _):
        """Update."""
        self.scan_buttons()
        self.light_leds()

        self.generate_next()

        self.running_totals.append(self.board_total * 1)
        if len(self.running_totals) > self.static_cycles:
            self.running_totals = self.running_totals[-self.static_cycles :]

        if self.mode == "RANDOM" and len(set(self.running_totals)) == 1:
            self.randomise()

        self.hue += 0.001

    def generate_next(self):
        """Generate next xtate."""
        self.board_total = 0
        self.next_board = Board(resolution=self.resolution, hue=self.hue)

        for i in range(self.board.resolution):
            for j in range(self.board.resolution):
                target_cell = self.board.get_cell(i, j)
                state = target_cell.state
                total = target_cell.neighbour_sum(self.board)
                self.board_total += total

                # https://en.wikipedia.org/wiki/Conway%27s_Game_of_Life#Rules
                if state == 0 and total == 3:
                    self.next_board.set_cell(i, j, 1)
                elif state == 1 and (total < 2 or total > 3):
                    self.next_board.set_cell(i, j, 0)
                else:
                    self.next_board.set_cell(i, j, state)

        self.board = self.next_board

    def draw(self, ctx):
        """Draw."""
        self.overlays = []
        self.overlays.append(Background(colour=rgb_from_hue((self.hue + 0.5) % 1.0)))

        self.overlays.extend(self.board.flattened())

        self.draw_overlays(ctx)

    def scan_buttons(self):
        """Buttons."""
        if self.button_states.get(BUTTON_TYPES["CANCEL"]):
            self.button_states.clear()
            self.minimise()

        if self.button_states.get(BUTTON_TYPES["CONFIRM"]):
            self.button_states.clear()
            self.randomise()

        if self.button_states.get(BUTTON_TYPES["RIGHT"]):
            self.button_states.clear()
            self.next_pattern()

        if self.button_states.get(BUTTON_TYPES["UP"]):
            self.button_states.clear()
            self.bump_resolution(direction="up")

        if self.button_states.get(BUTTON_TYPES["DOWN"]):
            self.button_states.clear()
            self.bump_resolution(direction="down")

    def light_leds(self):
        """Light lights."""
        brightness = 0.5

        colour = [
            gamma_corrections[int(c * brightness * 255)] for c in rgb_from_hue(self.hue)
        ]

        for index in range(12):
            tildagonos.leds[index + 1] = colour

        colour = [
            gamma_corrections[int(c * brightness * 255)]
            for c in rgb_from_hue(self.hue + 0.5)
        ]

        for index in range(6):
            tildagonos.leds[index + 13] = colour

        tildagonos.leds.write()


__app_export__ = GameOfLife
