"""Whole games, passing, the special keys, practice, and all of it with
keys."""
import random

import pygame
import pytest
from helpers import heard, make_app, run_for

from brain import EXPERT, NOVICE
from game import Questions, Reversi
from main import App
from players import OVER, Turns
from rules import BLACK, WHITE, Position


@pytest.fixture(autouse=True)
def at_once(monkeypatch):
    monkeypatch.setattr(Turns, "AT_ONCE", True)


def go(game, *names):
    for name in names:
        assert game.play(game.p.shape.square(name))


def wait(game):
    for _ in range(300):
        if not game.moving:
            return
        game.update(0.1)
    raise AssertionError("it does not end")


def clear(game, black=(), white=(), side=BLACK):
    square = game.p.shape.square
    game.p.men = {BLACK: sum(1 << square(s) for s in black),
                  WHITE: sum(1 << square(s) for s in white)}
    game.p.side = side


def test_a_move_is_pressed_down_as_on_the_handheld():
    game = Reversi(press=True)
    go(game, "d3")
    assert game.shown and len(game.flips) == 1 and not game.record
    assert game.clear() and game.shown is None
    go(game, "c4", "c4")
    assert len(game.record) == 1
    wait(game)
    assert game.shown and len(game.record) == 1  # it waits for you
    assert not game.play(0)                      # not another square
    assert not game.clear()
    game.play(game.shown)
    assert len(game.record) == 2 and game.mine


def test_wrong_moves_change_nothing():
    game = Reversi()
    for name in ("a1", "d4", "d6"):
        assert not game.play(game.p.shape.square(name))
    assert game.p.key == Position().key


def test_passing():
    game = Reversi(human=0, size=6)
    # black takes a2; white has no move, black goes on
    clear(game, black=["c1", "a3"], white=["b1", "b3", "c3"])
    go(game, "a1")
    assert ("passes", WHITE) in game.events and game.side == BLACK
    go(game, "d3")
    assert game.state == OVER and game.p.count(WHITE) == 0
    assert ("game over", 7, 0) in game.events


@pytest.mark.parametrize("size", [6, 8, 10])
@pytest.mark.parametrize("level", [NOVICE[0], EXPERT[1]])
def test_whole_games(size, level):
    wins = 0
    for seed in range(4):
        game, dice = Reversi(seed, level, size=size), random.Random(seed)
        for _ in range(2000):
            if game.state == OVER:
                break
            if game.moving:
                game.update(0.5)
            else:
                game.play(dice.choice(game.p.moves()))
        assert game.state == OVER and game.p.over()
        assert game.p.count(1) + game.p.count(-1) == 4 + len(game.record)
        wins += game.p.count(WHITE) > game.p.count(BLACK)
    assert wins >= 2


def test_taking_back_to_the_start():
    game = Reversi(seed=3)
    for _ in range(3):
        game.play(game.p.moves()[0])
        wait(game)
    keys = [p.key for p in game.past if p.side == BLACK]
    while keys:
        assert game.undo() and game.p.key == keys.pop()
    assert not game.undo() and game.helped
    assert game.p.key == Position().key


def test_changing_sides():
    game = Reversi(seed=3)
    assert game.swap() and game.human == WHITE
    assert not game.helped                       # before the first move
    wait(game)
    assert len(game.record) == 1 and game.mine
    assert game.swap() and game.human == BLACK and game.helped


def test_stopping_the_last_level(monkeypatch):
    """The highest level thinks until somebody presses ST."""
    import time
    monkeypatch.setattr(Turns, "AT_ONCE", False)
    game = Reversi(seed=3, level=EXPERT[8])
    go(game, "d3")
    start = time.time()
    while game.moving and time.time() < start + 20:
        game.update(0.02)
        time.sleep(0.01)
        if time.time() > start + 1.5:
            game.stop()
    assert len(game.record) == 2 and time.time() < start + 10


def test_the_problem_mode():
    game = Reversi(seed=3)
    square = game.p.shape.square
    game.edit()
    assert game.put(square("e6"), BLACK) == BLACK
    assert game.put(square("d4"), BLACK) == BLACK    # white before
    assert game.put(square("d4"), BLACK) == 0
    game.leave_edit(WHITE)
    assert game.human == WHITE and game.side == WHITE


def test_the_time_limit():
    game = Reversi(seed=3, limit=5)
    game.update(4.9)
    assert not game.record
    game.update(0.2)
    assert len(game.record) == 1 and ("too late",) in game.events


def test_practice():
    game = Questions("count", 3, 1)
    before = game.asked
    game.reply(game.answer + 1)
    assert game.asked == before
    while game.state != OVER:
        game.reply(len(game.p.flips(game.square)))
    assert game.good == 2
    game = Questions("best", 2, 1)
    while game.state != OVER:
        game.reply(game.answer)
    assert game.good == 2


# ---- with sounds and keys ------------------------------------------------
@pytest.fixture
def app(tmp_path):
    app = make_app(tmp_path)
    app.welcoming = False
    app.set_option("Game type", "original")
    return app


def write(app, text):
    for letter in text:
        app.key(getattr(pygame, f"K_{letter}"))


@pytest.mark.parametrize("line", [*App.PLAYS])
def test_every_game_starts_asks_and_draws(app, line):
    app.actions()[line]()
    run_for(app, 1, 0.05)
    app.draw()
    write(app, "d3")
    for key in (pygame.K_RETURN, pygame.K_RETURN, pygame.K_UP,
                pygame.K_DELETE, pygame.K_PAGEDOWN, pygame.K_u):
        app.key(key)
        app.draw()
    run_for(app, 2, 0.05)
    for key in app.now.questions():
        app.key(key)
        assert len(app.spoken[-1]) > 4
    app.key(pygame.K_ESCAPE)
    app.key(pygame.K_ESCAPE)
    assert app.page == "game"


def test_a_move_of_the_original(app):
    app.start_play("The original game", 3)
    run_for(app, 1)
    write(app, "d3")
    assert app.spoken[-1] == "d3, empty."
    app.key(pygame.K_RETURN)
    run_for(app, 1)
    assert "Black d3 turns d4." in app.spoken[-1]
    steady, flash = app.now.lights()
    square = app.game.p.shape.square
    assert (steady, flash) == ({square("d3")}, {square("d4")})
    app.draw()
    app.key(pygame.K_RETURN)
    run_for(app, 3, 0.05)
    assert "White " in app.spoken[-1]
    assert app.game.shown is not None
    app.key(pygame.K_SPACE)                      # press the computer's move
    run_for(app, 1)
    assert "Black 3, white 3." in app.spoken[-1]


def test_the_special_keys(app):
    app.start_play("The original game", 3)
    write(app, "k")
    assert app.spoken[-1] == "Level 2." and app.game.level == NOVICE[1]
    steady, _ = app.now.lights()
    assert steady == {app.game.p.shape.square("h2")}
    app.draw()
    run_for(app, 3)
    write(app, "m")
    assert " turns " in app.spoken[-1] and app.now.lights()[0]
    write(app, "v")
    assert app.spoken[-1] == "Black: row 4: e; row 5: d. " \
                             "White: row 4: d; row 5: e."
    app.draw()
    write(app, "v")                              # white pieces
    write(app, "d4")
    app.key(pygame.K_RETURN)
    assert app.spoken[-1] == "d4 empty."
    write(app, "vv")                             # black ones, and choose
    app.key(pygame.K_RETURN)
    assert "Press a piece" in app.spoken[-1]
    write(app, "e4")
    app.key(pygame.K_RETURN)
    run_for(app, 1)
    assert app.now.view == "" and app.game.side == BLACK


def test_the_monitor_refuses_wrong_moves(app):
    app.start_play("Monitor for two", 3)
    write(app, "d4")
    app.key(pygame.K_RETURN)
    run_for(app, 1)
    assert "d4 has a white piece." in app.spoken[-1]
    write(app, "d3")
    app.key(pygame.K_RETURN), app.key(pygame.K_RETURN)
    assert app.game.side == WHITE and not app.game.moving


def test_records_are_only_for_games_without_help(app):
    for helped in (True, False):
        app.start_play("The original game", 3)
        clear(app.game, black=["a1"], white=["b1"])
        app.game.helped = helped
        write(app, "c1")
        app.key(pygame.K_RETURN), app.key(pygame.K_RETURN)
        run_for(app, 3)
        assert "Black 3, white 0. You win." in app.spoken[-1]
        assert ("original" in app.records) == (not helped)


def test_moves_and_analysis(app):
    app.set_option("Game type", "extended")
    app.start_play("Reversi", 3)
    write(app, "v")
    assert app.spoken[-1] == "Moves: d3 turns 1, c4 turns 1, f5 turns 1, " \
                             "e6 turns 1."
    app.now.cursor = 0
    app.key(pygame.K_PAGEDOWN)
    assert app.spoken[-1] == "d3, empty."
    app.key(pygame.K_PERIOD)
    assert app.spoken[-1] == "d3 turns d4."
    app.key(pygame.K_q)
    assert app.spoken[-1].startswith("The best moves:")
    assert app.game.helped


def test_ten_rows(app):
    app.set_option("Game type", "extended")
    app.start_play("Big board", 3)
    write(app, "j0")
    assert app.spoken[-1] == "j10, empty."
    app.start_play("Small board", 3)
    write(app, "j6")
    assert app.now.cursor != 100


def test_the_words_name_every_piece(app):
    app.set_option("Game type", "extended")
    app.start_play("Reversi for two", 3)
    dice = random.Random(5)
    for _ in range(30):
        app.game.play(dice.choice(app.game.p.moves()))
    for side in (BLACK, WHITE):
        found = 0
        for row in app.now.men_text(side).split(": ", 1)[1].split("; "):
            number, letters = row.strip(".").split(": ")
            for part in letters.split(", "):
                ends = part.split(" to ")
                for x in range(ord(ends[0]), ord(ends[-1]) + 1):
                    square = app.game.p.shape.square(
                        chr(x) + number.split()[1])
                    assert app.game.p.at(square) == side
                    found += 1
        assert found == app.game.p.count(side)


@pytest.mark.parametrize("line", ["How many turn", "The best end"])
@pytest.mark.parametrize("key", [pygame.K_DELETE, pygame.K_MINUS])
def test_the_answer_can_be_cleared(tmp_path, line, key):
    app = make_app(tmp_path)
    app.start_play(line, 7)
    app.now.game_key(pygame.K_1)
    app.now.game_key(key)
    assert app.now.number == "" and app.page == "game"


def hold(monkeypatch, control: bool) -> None:
    monkeypatch.setattr(pygame.key, "get_mods",
                        lambda: pygame.KMOD_LCTRL if control else 0)


@pytest.mark.parametrize("line, last", [
    ("Small board", "6"), ("Reversi for two", "8"), ("Big board", "10")])
def test_far_jumps(app, monkeypatch, line, last):
    app.set_option("Game type", "extended")
    app.start_play(line, 3)
    side = "abcdefghij"[int(last) - 1]

    def go(key, control=False):
        hold(monkeypatch, control)
        app.key(key)
        return app.spoken[-1].split(",")[0]
    assert go(pygame.K_HOME) == "a1"
    assert go(pygame.K_END) == f"a{last}"
    assert go(pygame.K_HOME, True) == f"{side}1"
    assert go(pygame.K_END, True) == side + last
    before = len(heard(app, "edge"))
    assert go(pygame.K_END, True) == side + last  # it is there already
    assert len(heard(app, "edge")) == before + 1
    assert go(pygame.K_LEFT, True) == f"a{last}"
    assert go(pygame.K_UP, True) == "a1"
    assert go(pygame.K_RIGHT, True) == f"{side}1"
    assert go(pygame.K_DOWN, True) == side + last
    assert go(pygame.K_UP) == f"{side}{int(last) - 1}"
