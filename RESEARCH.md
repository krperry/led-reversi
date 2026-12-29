# Research

The original is the Reversi Sensory Challenger, model RSC, by Fidelity
Electronics. The Reversi Challenger came out in July 1980. We read the manual
of the version with 18 levels, printed in 1981. It tells what every key and
light does, and this game follows it. The brochure for the first version
speaks of nine levels.

## Sources

Read in December 2026:

- **Manual:** [Reversi Sensory Challenger, owner's
  manual](http://alain.zanchetta.free.fr/docs/Fidelity/Fidelity_Reversi_EN.pdf),
  kept by Alain Zanchetta
- **History:**
  [schaakcomputers.nl](https://schaakcomputers.nl/hein_veldhuis/database/click.php?id=19)
- **Look of the board:** the [layout in
  MAME](https://github.com/mamedev/mame/blob/master/src/mame/layout/fidel_rsc.lay),
  in the public domain
- **Numbers for the tests:** counts of moves that authors of programs publish
  and agree on

## How the original plays

| Fact | Finding | Source |
|---|---|---|
| Board | 8 by 8 squares, each with a switch and a light | manual |
| Keys | RE, tone, PV, LV, CL, DM, RV and ST | manual |
| A move | press the square: its light stays on and the pieces to turn flash; press again | manual |
| Levels | nine for novices and nine for experts, shown in column H; level 9 has no end | manual |
| Set-ups | A crosswise, B side by side | manual |
| PV | white lit and black flashing; again and again for the problem mode | manual |
| RV | takes back moves up to the start | manual |
| ST | changes sides, or stops the thinking | manual |
| Random play | off at first | manual |
| Sound | tones for moves and mistakes, and a melody when you win | manual |

## Guesses and choices

- How high and long the tones were, and the notes of the melody. These are our
  own.
- How the program thinks, and how strong its levels are. Ours is faster: up to
  level 8 it needs a few seconds, where the machine took up to four minutes.
- The colours, which we took from pictures.
- The computer beats you without a word in the manual. Here three low notes
  tell it.

## Not in the original

- The sounds that tell a blind player what the lights show, and all speech.
  One setting turns them off.
- The pieces turn by themselves in the picture. On the old board people turned
  them by hand.
- Arrows, spoken squares and moves, and the questions
- You may press another square without pressing CL first
- RV takes back your move and the computer's together
- The set-up, the levels and the monitor are also in the menus

Black begins. A move must turn at least one piece, and all trapped lines turn.

Who cannot move passes, and the game tells it. If nobody can move, the game
ends and the pieces are counted. Empty squares count for nobody.

The high scores keep by how many pieces you won. A game with help does not
count: a move shown or taken back, sides changed after the first move, or the
problem mode.

## Where everything here comes from

- **Rules, drawing and words:** written for this game.
- **Sounds:** made from arithmetic by `sounds.py` and `waves.py`. There are no
  recordings of any device, and no music.
- **Voice in the opening announcement:** the speech that comes with Windows.
- **Code for menus, speech and sound:** adapted from LED Baseball and LED
  Football, by the same author, under the MIT License.
- **Icon:** drawn by `picture.py`.

No program, picture or recording of the handheld is in this game. The manual
and pictures were only used to learn how it plays and what it looks like.
