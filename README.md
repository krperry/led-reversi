# LED Reversi

Reversi for blind and sighted players. The original game plays like Fidelity's
Reversi Sensory Challenger, which began in 1980 and has 18 levels: a black
machine with a green board, a light in every square and eight keys. You can
play it entirely by ear, and both kinds of player play the same game by the
same rules.

The extended games have a small and a big board, a time limit, analysis and
practice.

Play starts the original. To play the newer games, set Game type in the main
menu to extended.

## Start

On Windows, download the installer from the [latest
release](https://github.com/krperry/led-reversi/releases/latest) and run it.
You do not need Python or an administrator password. The installer is not
signed, so Windows may warn about it. If there is no release yet, run it from
the source code.

To run from the source code, install [uv](https://docs.astral.sh/uv/) and use:

    uv run main.py

It speaks through JAWS, NVDA or another running screen reader, and uses
Windows speech if there is none.

New to the game? Open Help, then Learn the sounds.
[ACCESSIBILITY.md](ACCESSIBILITY.md) teaches the game by ear.

## How to play

This plays like the Reversi Sensory Challenger by Fidelity, which began in
1980. Its board feels each square that you press, and each square has a light.

You have black and begin. Put a piece where it traps white pieces in a
straight line between two black ones: they turn black. A move must turn
something, and all trapped lines turn. Who cannot move passes. At the end the
most pieces win.

Go to a square with the arrows, or type it, such as D 3. Enter presses it. Its
light goes on, and the pieces that will turn flash. Enter again presses the
move down. The computer lights its move in the same way, and you press Enter
for it. The option Finish a move can do that by itself.

Control with an arrow key goes to the end of the row or column. Home and End go
to the top left and bottom left corners, and Control with Home and End to the
top right and bottom right corners.

Delete clears your move before you press it down. U takes moves back, up to
the start. M shows the move that the computer would make for you.

S changes sides: the computer takes your colour and moves. Before the first
move, it begins the game. While it thinks, S stops it, and it plays the best
move that it has found.

K goes to the next level. There are nine for novices and nine for experts.
Level 9 can think for minutes, until you press S.

V verifies the board: black squares flash, white ones stay lit. V again is the
problem mode. There Enter puts or takes a white piece, after V once more a
black one. Then V ends it, and you press a piece of the colour that you want
to play.

The monitor is for two people. The machine only watches the rules.

| Key | What it does |
|---|---|
| Arrow keys | Look at the squares |
| Control with an arrow key | Go to the end of the row or column |
| Home and End | The top left corner, and the bottom left corner |
| Control with Home and End | The top right corner, and the bottom right corner |
| A letter and a number | Go to a square, such as D 3 |
| Enter or Space | Press this square, or press the move down |
| Delete | Clear your move before it is pressed down |
| W | Who moves, and what waits |
| L | The last move |
| P and O | Your squares, and the other side's squares |
| T | Count the pieces |
| M | Show a move for you |
| U | Take back |
| S | Change sides, or stop the computer's thinking |
| K | The next level |
| V | Verify the board, then the problem mode |

These keys work in every game:

| Key | What it does |
|---|---|
| R | What happened last |
| Backspace, or Grave (`) | The last message again |
| F1 | What to do now. Press it again for the full help page. |
| Escape | Stop the game and open the game menu |

The question keys never change the game. The mouse can press the keys and
cards in the picture, but is never needed.

## Choose a game

The main menu has Play, Game type, the game, Options, High scores, Settings
and Help. The game remembers what you chose, also the next time you start it.

Game type is original or extended.

### The original games

- **The original game:** you against the machine
- **Monitor for two:** two people play, and the machine only watches the rules

Options:

- **Group of levels:** novice; expert. At first novice. In the original:
  novice or expert.
- **Level of play:** 1; 2; 3; 4; 5; 6; 7; 8; 9. At first 1. In the original: 1
  to 9. Level 9 thinks until you press S.
- **First four pieces:** A; B. At first A. A is crosswise, B side by side.
- **Random play:** on or off. At first off. Off: the computer always plays the
  same way. On: it picks among moves that are equally good.
- **Finish a move:** press it down; by itself. At first press it down. Press
  it down with Enter, as on the handheld, or let it finish by itself.
- **Computer speed:** slow; regular; fast. At first regular. The pause before
  the computer thinks.

### The extended games

- **Reversi:** the pieces turn by themselves; nine levels
- **Reversi for two:** two people at one keyboard
- **Small board:** 6 by 6 squares
- **Big board:** 10 by 10 squares

Options:

- **Computer's level:** 1; 2; 3; 4; 5; 6; 7; 8; 9. At first 2. In the new
  games: 1 to 3 are novices, 4 to 9 experts.
- **Your colour:** black; white; by chance. At first black. Black begins.
- **Time for a move:** none; 5 seconds; 10 seconds; 20 seconds. At first none.
  When it is up, the game makes a move by chance.
- **Taking back:** allowed; not allowed. At first allowed. A game with a move
  taken back is not a high score.
- **Show moves:** on or off. At first off. The picture marks your moves, and
  their squares sound different.
- **Random play:** on or off. At first off. Off: the computer always plays the
  same way. On: it picks among moves that are equally good.
- **Computer speed:** slow; regular; fast. At first regular. The pause before
  the computer thinks.
- **Practice:** How many turn; The best end.

## How to play the extended games

The rules are those of the original, but the pieces turn by themselves, with
one bell for each. Black begins.

The computer has nine levels. The first three are novices that like many
pieces. The others know that corners and free moves are worth more.

The small board has 6 by 6 squares, and the big one 10 by 10. They keep their
own high scores.

V tells all your moves, with the number of pieces that turn. Page Down and
Page Up go from one move to the next. I tells what the square under the cursor
would turn, on boards up to 8 by 8, and period does it on every board.

Q tells the three moves that the computer thinks are best. Near the end it
plays all to the end and tells the exact result. U takes back. After either,
the game does not count for the high scores.

With a time limit, the game makes a move by chance for you when the time is
up.

In How many turn, type the number of pieces that a move turns. In The best
end, seven squares are empty, and one move is the best.

| Key | What it does |
|---|---|
| Arrow keys | Look at the squares |
| Control with an arrow key | Go to the end of the row or column |
| Home and End | The top left corner, and the bottom left corner |
| Control with Home and End | The top right corner, and the bottom right corner |
| A letter and a number | Go to a square, such as D 3 |
| Enter or Space | Press this square, or press the move down |
| Delete | Clear your move before it is pressed down |
| W | Who moves, and what waits |
| L | The last move |
| P and O | Your squares, and the other side's squares |
| T | Count the pieces |
| V | All your moves |
| Page Down and Page Up | The next or the last move |
| Period or I | What this square would turn |
| Q | The best moves |
| U | Take back |
| N | All moves of the game |
| 0 to 9 | In How many turn: your answer |

## Practice

Practice is in Options, when Game type is extended.

- **How many turn:** count the pieces that a move turns
- **The best end:** seven empty squares and one best move

## Game controller

You can play with a game controller, but you never need one. Turn on Game
controllers in Settings, and it works as soon as you connect it. The names are
those of an Xbox controller. On a PlayStation controller, A is Cross, B is
Circle, X is Square and Y is Triangle.

### The original game

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Look at the squares. |
| A | Press this square, or press the move down. |
| B | Clear your move before it is pressed down. |
| X | Your squares. |
| Y | The other side's squares. |
| Left bumper | Who moves, and what waits. |
| Right bumper | The last move. |
| Left trigger | Count the pieces. |
| Right trigger | Show a move for you. |
| Right stick, left and right | Choose a character. Press the stick to type it. Go to a square, such as D 3. |
| Right stick, up and down | Choose one of these, and press the stick to do it: The top left corner; The bottom left corner; Take back; Change sides, or stop the computer's thinking; The next level; Verify the board, then the problem mode. |

### The new games

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Look at the squares. |
| A | Press this square, or press the move down. |
| B | Take back. |
| X | Your squares. |
| Y | The other side's squares. |
| Left bumper | Who moves, and what waits. |
| Right bumper | The last move. |
| Left trigger | Count the pieces. |
| Right trigger | All your moves. |
| Right stick, left and right | Choose a character. Press the stick to type it. Go to a square, such as D 3. In How many turn: your answer. |
| Right stick, up and down | Choose one of these, and press the stick to do it: The top left corner; The bottom left corner; Clear your move before it is pressed down; The next move; The last move; What this square would turn; The best moves; All moves of the game. |

### In every game

| Control | What it does |
| --- | --- |
| Start | Stop the game and open the game menu, or go on. |
| Back | What to do now. Press it again for the full help page. |
| Press the left stick | The last message again. |

### In the menus

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Up and down choose a line. Hold it to go on. Left goes back. |
| A | Choose the line. |
| B | Go back. |
| X | The last message again. |
| Left and right bumper | The first and the last line. |
| Back | Help. |

The controller vibrates with what happens in the game, if it can. Controller
vibration, in Settings, turns that on or off.

## Updates and problem reports

If you installed this game by itself, it can look for a new version. Choose
Check for updates in the main menu. If there is one, you hear its number, and
you decide whether to install it. Your scores and settings stay. The game
looks by itself only if you turn on Look for updates at the start, in
Settings. Then it asks GitHub, where the game is published, and tells it
nothing about you.

If the game stops with an error or does not answer any more, it writes a
report. The next time you open the game, it asks what to do with it. You can
also choose Send a problem report in the Help menu. You can read the report,
save a copy, write an email with it, or delete it. Nothing is ever sent until
you send the email yourself.

The report tells what went wrong in the game, and the versions of the game, of
Windows and of your screen reader. Your name, your files and other personal
information are not in it. Open the log folder shows where the reports are.
Only the last five are kept.

If you play this game in LED Games, the lines for updates and reports are in
the Settings of LED Games instead. Game controllers, Controller vibration,
Sounds for blind players and the Opening announcement follow the Settings of
LED Games there, until you change one of them in this game.

## Settings

The game remembers your choices and high scores in `%APPDATA%\LED Reversi`.

- Sounds for blind players: on or off. When off, a game has only the game
  sounds and no speech. Then it plays like the handheld.
- Game sounds: on or off. These are all the other sounds in a game.
- Announcements: full, short or off
- Speakers: stereo or mono
- Volumes: a master volume and one for each kind of sound. Each can be turned
  off.
- Display: brightness, high contrast, full screen. The window can be any size.
- Opening announcement: on, off, or play it now
- Try the sound device again: if it did not open at the start
- Restore the default settings: asks first

Settings change what you hear and see. They never make the game easier. Your
screen reader sets the volume of the speech.

## Menus

Use Up and Down Arrow or Tab, then Enter or Right Arrow. Left Arrow or Escape
goes back. The mouse also works. Leaving the window stops the game.

## Opening announcement

An announcer welcomes you each time the game starts. Any key skips it, and it
can be turned off or played again in Settings. The words are in
`assets/announcement.txt`. This makes `assets/welcome.wav` from them with
Windows speech:

    uv run make_announcement.py

To use a better voice, record the words and the last line as two 16-bit WAV
files:

    uv run make_announcement.py --voice words.wav --call shout.wav

## Build the Windows installer

    pwsh -File build.ps1

This compiles the game with PyInstaller, runs a self-test on the result and
makes `dist/LEDReversiSetup-<version>.exe` with Inno Setup 6. If Inno Setup is
not in `C:\tools\Inno Setup 6`, change the path in `build.ps1`.

The game is made for Windows. The rules, sounds and picture should also work
on Linux and macOS, but that has not been tried.

## Make a release

1. Set the new version in `main.py` and `pyproject.toml`.
2. Add a part for it to the top of `CHANGELOG.md`.
3. Commit and push to `main`.
4. Run `pwsh -File release.ps1`.

## Files

- `rules.py`: the rules, on boards of any size
- `brain.py`: how the computer looks ahead
- `game.py`: games, the special keys and practice
- `handheld.py`: keys, words and sounds of the original
- `tables.py`: keys, words and sounds of the new games
- `gamepad.py` and `gamepad_keys.py`: game controllers, the same in all LED
  games
- `main.py`: the menus, options and high scores
- `tablesounds.py`: sounds that several games share
- `players.py`: one running game, and the app around it
- `engine.py`: the steady clock under the rules
- `gamemenu.py` and `shell.py`: menus, speech, settings and the window
- `picture.py`, `device.py` and `panel.py`: the drawing
- `sounds.py` and `waves.py`: every sound, made from arithmetic
- `make_announcement.py`, `make_icon.py` and `make_help.py`: make the files in
  `assets`
- `tests/`: run with `uv run pytest`

More to read: [ARCHITECTURE.md](ARCHITECTURE.md), [RESEARCH.md](RESEARCH.md),
[TESTING.md](TESTING.md), [CHECKLIST.md](CHECKLIST.md),
[CHANGELOG.md](CHANGELOG.md) and [ANNOUNCEMENT.md](ANNOUNCEMENT.md).

## License and credits

LED Reversi is open source under the [MIT License](LICENSE). It is by Ken
Perry and builds on [LED Baseball](https://github.com/krperry/led-baseball)
and [LED Football](https://github.com/krperry/mattal-football).

The installer also contains Python, pygame-ce (LGPL), numpy,
accessible_output2 and other libraries under their own licenses. Their texts
are in the `licenses` folder where the game is installed.

This is a fan-made game. It is not connected with Fidelity, and contains no
part of its programs, manuals or artwork.
