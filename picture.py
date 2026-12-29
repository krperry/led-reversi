"""Draws LED Reversi: the black machine with its green board and a light in
each square, and a plain board for the new games."""
import pygame

from device import CYAN, Device
from panel import BLACK, RED, WHITE, YELLOW


class Board(Device):
    CASE, TRIM = (26, 48, 38), (170, 220, 190)

    def piece(self, surface, center, size, side) -> None:
        """Black has a ring, and white has a dot."""
        x, y = center
        fill, line = ((18, 18, 20), WHITE) if side > 0 else (
            (242, 242, 236), BLACK)
        if side > 0 or self.contrast:
            pygame.draw.circle(surface, WHITE, center, size + 2)
        pygame.draw.circle(surface, fill, center, size)
        if side > 0:
            pygame.draw.circle(surface, line, center, size * 6 // 10, 2)
        else:
            pygame.draw.circle(surface, line, center, size // 5)

    def board(self, surface, left, top, step, play, moves=(), lights=None
              ) -> None:
        shape, p = play.shape, play.game.p
        green, line = (26, 150, 84), BLACK
        if self.contrast:
            green, line = BLACK, WHITE
        for square in shape.squares:
            x, y = shape.spot(square)
            box = pygame.Rect(left + x * step, top + y * step, step, step)
            pygame.draw.rect(surface, green, box)
            pygame.draw.rect(surface, line, box, 1)
            there = p.at(square)
            if square == play.game.shown:
                there = play.game.side   # the new piece lies there already
            center = box.center
            if lights:
                center = box.centerx - 4, box.centery + 4
            if there:
                self.piece(surface, center, step * 36 // 100, there)
            if square in moves:
                pygame.draw.circle(surface, CYAN, center, step // 8)
            if lights:
                steady, flash = lights
                on = square in steady or square in flash and \
                    pygame.time.get_ticks() // 350 % 2 == 0
                spot = box.right - 8, box.top + 8
                self.lamp(surface, spot, on, RED, 5)
            if square == play.cursor:
                pygame.draw.rect(surface, YELLOW, box.inflate(-4, -4), 4)
        for i in range(shape.size):
            half = step // 2
            self.text(surface, "ABCDEFGHIJ"[i],
                      (left + i * step + half, top - 13), 17)
            self.text(surface, str(i + 1),
                      (left - 15, top + i * step + half), 17)

    # ---- the original ----------------------------------------------------
    def handheld(self, surface, play, steady, flash) -> None:
        g = play.game
        self.body(surface, (290, 138, 660, 534), (22, 22, 24), radius=22)
        self.text(surface, "LED REVERSI", (565, 160), 24)
        self.board(surface, 345, 200, 56, play, lights=(steady, flash))
        thinks = g.moving and pygame.time.get_ticks() // 300 % 2
        self.lamp(surface, (882, 196), g.mine or thinks, RED, 8)
        self.text(surface, "PLAY", (882, 172), 16)
        cream = (226, 226, 216)
        for i, (name, key) in enumerate((
                ("RE", None), ("PV", pygame.K_v), ("LV", pygame.K_k),
                ("CL", pygame.K_DELETE), ("DM", pygame.K_m),
                ("RV", pygame.K_u), ("ST", pygame.K_s))):
            center = 882, 244 + i * 62
            pygame.draw.circle(surface, (120, 160, 130), center, 27)
            pygame.draw.circle(surface, cream if key else (150, 150, 146),
                               center, 23)
            self.text(surface, name, center, 20, BLACK)
            if key:
                self.hot.append((pygame.Rect(center[0] - 27, center[1] - 27,
                                             54, 54), key))

    # ---- the new board ---------------------------------------------------
    def modern(self, surface, play, moves) -> None:
        g = play.game
        size = play.shape.size
        step = 500 // size
        self.board(surface, 370, 166, step, play, moves)
        for side in (1, -1):
            y = 280 if side > 0 else 500
            self.piece(surface, (1000, y - 50), 24, side)
            self.segments_at(surface, (1000, y + 20), f"{g.p.count(side):2}",
                             30, RED)
            if g.side == side:
                pygame.draw.rect(surface, YELLOW, (930, y - 88, 140, 150), 3,
                                 border_radius=10)
        for i, (name, key) in enumerate((
                ("PLAY", pygame.K_RETURN), ("NEXT", pygame.K_PAGEDOWN),
                ("BACK", pygame.K_u), ("BEST", pygame.K_q))):
            self.key(surface, (110, 250 + i * 80, 150, 60), name, key,
                     size=20)


def draw_icon(big: pygame.Surface) -> None:
    big.fill((26, 150, 84))
    pygame.draw.line(big, BLACK, (512, 0), (512, 1024), 20)
    pygame.draw.line(big, BLACK, (0, 512), (1024, 512), 20)
    for x, y, side in ((0, 0, -1), (1, 0, 1), (0, 1, 1), (1, 1, -1)):
        center = 256 + x * 512, 256 + y * 512
        pygame.draw.circle(big, WHITE, center, 204)
        pygame.draw.circle(big, (18, 18, 20) if side > 0 else WHITE, center,
                           190)
        pygame.draw.circle(big, WHITE if side > 0 else BLACK, center, 110,
                           20)
