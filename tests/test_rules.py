"""The rules of Reversi, and the computer's search."""
import random

import pytest

from brain import EXPERT, NOVICE, WIN, Brain, choose
from rules import BLACK, SHAPES, WHITE, Position, bits, perft

EIGHT = SHAPES[8]


def board(*rows, side=BLACK):
    """A position from a drawing: b, w and points."""
    p = Position(SHAPES[len(rows)])
    p.men = {BLACK: 0, WHITE: 0}
    for y, row in enumerate(rows):
        for x, letter in enumerate(row):
            if letter in "bw":
                p.men[BLACK if letter == "b" else WHITE] |= \
                    1 << p.shape.at(x, y)
    p.side = side
    return p


def names(p, squares):
    return {p.shape.name(s) for s in squares}


def slow_flips(p, square):
    """The rule once more, step by step with rows and columns."""
    x, y = p.shape.spot(square)
    found = []
    if p.at(square):
        return []
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            line, i, j = [], x + dx, y + dy
            while (dx or dy) and 0 <= i < p.shape.size \
                    and 0 <= j < p.shape.size:
                there = p.at(p.shape.at(i, j))
                if there == p.side:
                    found += line
                    break
                if not there:
                    break
                line.append(p.shape.at(i, j))
                i, j = i + dx, j + dy
    return sorted(found)


def test_the_number_of_ways_to_play():
    """Numbers that programs all over the world agree on."""
    for depth, count in enumerate((4, 12, 56, 244, 1396, 8200), 1):
        assert perft(Position(), depth) == count


def test_the_two_set_ups():
    p = Position()
    assert names(p, bits(p.men[BLACK])) == {"e4", "d5"}
    assert names(p, bits(p.men[WHITE])) == {"d4", "e5"}
    assert names(p, p.moves()) == {"d3", "c4", "f5", "e6"}
    p = Position(setup="B")
    assert names(p, bits(p.men[BLACK])) == {"e4", "e5"}
    assert names(p, p.moves()) == {"c3", "c4", "c5", "c6"}


@pytest.mark.parametrize("size", [6, 8, 10])
def test_the_fast_way_and_the_slow_way_agree(size):
    for seed in range(12):
        p, dice = Position(SHAPES[size]), random.Random(seed)
        while not p.over():
            moves = p.moves()
            assert moves == [s for s in p.shape.squares if slow_flips(p, s)]
            if not moves:
                p.side = -p.side
                continue
            square = dice.choice(moves)
            before = p.count(1) + p.count(-1)
            expected = slow_flips(p, square)
            assert p.play(square) == expected
            assert p.count(1) + p.count(-1) == before + 1
            assert not p.men[1] & p.men[-1]


def test_all_eight_ways_turn_at_once():
    p = board("b..b..b.", ".w.w.w..", "..www...", "bww.wwwb", "..www...",
              ".w.w.w..", "b..w..b.", "...b....")
    flips = p.play(p.shape.square("d4"))
    assert len(flips) == 18 and p.count(WHITE) == 0


def test_edges_and_gaps():
    # a line does not go on into the next row, or over an empty square
    p = board("......ww", "b.......", *["........"] * 6)
    assert p.moves() == []
    p = board("bww.....", *["........"] * 7)
    assert names(p, p.moves()) == {"d1"}
    p = board("bw.wb...", *["........"] * 7)
    assert names(p, p.moves()) == {"c1"}
    p = board("bwbwwb..", ".......w", *["........"] * 6)
    assert p.moves() == []
    # only trapped pieces up to the nearest own one turn
    p = board(".wbwwb..", *["........"] * 7)
    assert names(p, p.play(p.shape.square("a1"))) == {"b1"}


def test_corners():
    p = board("........", ".w......", "..b.....", *["........"] * 5)
    assert names(p, p.moves()) == {"a1"}


# ---- the computer ----------------------------------------------------------
def test_the_end_is_played_out():
    """Compare with a search that looks at everything."""
    def worth(p, passed=False):
        moves = p.moves()
        if not moves:
            if passed:
                return p.count(p.side) - p.count(-p.side)
            p.side = -p.side
            value = -worth(p, True)
            p.side = -p.side
            return value
        best = -99
        for square in moves:
            q = p.copy()
            q.play(square)
            best = max(best, -worth(q))
        return best

    checked = 0
    for seed in range(20):
        p, dice = Position(), random.Random(seed)
        for _ in range(54):
            if not p.moves():
                break
            p.play(dice.choice(p.moves()))
        if not p.moves():
            continue
        checked += 1
        brain = Brain(p.men[p.side], p.men[-p.side], p.shape, EXPERT[6])
        scores = brain.scores(p.moves(), 6)
        assert max(scores.values()) == worth(p) * WIN
        q = p.copy()
        q.play(choose(p.men[p.side], p.men[-p.side], p.shape, EXPERT[7]))
        assert -worth(q) == worth(p)
    assert checked > 5


def test_it_takes_a_corner():
    p = board("........", ".w......", "..b.....", "...bw...", "...wb...",
              *["........"] * 3)
    for level in EXPERT[:4]:
        assert choose(p.men[1], p.men[-1], p.shape, level) == 0


def test_the_same_seed_gives_the_same_move():
    p = Position()
    p.play(p.shape.square("d3"))
    moves = {choose(p.men[-1], p.men[1], p.shape, EXPERT[4], 7)
             for _ in range(3)}
    assert len(moves) == 1


def points(strong, weak, games):
    total = 0
    for seed in range(games):
        p, dice, count = Position(), random.Random(seed), 0
        side = WHITE if seed % 2 else BLACK
        while not p.over():
            moves = p.moves()
            if not moves:
                p.side = -p.side
                continue
            count += 1
            level = strong if p.side == side else weak
            p.play(dice.choice(moves) if count < 5 else choose(
                p.men[p.side], p.men[-p.side], p.shape, level, count, True))
        more = (p.count(1) - p.count(-1)) * side
        total += (more > 0) - (more < 0)
    return total


def test_higher_levels_and_experts_win_more():
    assert points(NOVICE[3], NOVICE[0], 8) >= 3
    assert points(EXPERT[2], EXPERT[0], 8) >= 4
    assert points(EXPERT[1], NOVICE[1], 8) >= 3
