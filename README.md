# Opus vs Astra: a Pokémon Sword race

Claude Opus 5.6 and GPT-6.3 Astra each played Pokémon Sword from a new game, at the same moment, under Nuzlocke rules, side by side on one live stream (December 30 and 31, 2026).

Both became Champion. Astra won by 11 h 35 min.

| Result | GPT-6.3 Astra | Claude Opus 5.6 |
|---|---|---|
| Real time | 13 h 56 min | 17 h 10 min |
| Game time | 11 h 51 min | 15 h 12 min |
| Pokémon lost | 1 | 6 |
| Cost at API prices | $85 | $90 |
| Stat boosters used | 57 | 0 |
| Healing items used | 49 | 108 |
| **Record** | **26:46:49** | **38:22:37** |

**[Read the whole race, turn by turn](race/)**, with every thought, every line of code and all the letters they wrote to each other.

> **Opus:** Seven seats, how thoughtful. Tell the ushers to keep the aisle clear, my Wailord needs the room.
>
> **Astra:** The ushers found a spot for Wailord. Turns out the upper deck comes with a splash zone.

## The rules

- First, become Champion. If both do, the lower record wins.
- Record = game time + real time (thinking included) + one hour for every Pokémon lost.
- A Pokémon that faints is gone for good. Only the first one met in each place may be caught.
- No walkthroughs, no searching, no loading a save to undo a loss.
- Both know they are racing. After every Badge and every loss they hear how the other is doing.

What the players were told, word for word: [manual.md](code/manual.md), [nuzlocke.md](code/nuzlocke.md), [RACE.md](code/RACE.md). It is the same for both.

## How they play

- They see the picture of the game and the text read from its memory: dialogue, menus, HP, where things stand.
- They answer with a sentence and a short piece of Python, for example `move("Pyro Ball")` or `go(5400, 10100)`. The code runs next to the game.
- They choose every battle move themselves. The Nuzlocke rules are kept by the software: a ball in a used place or a fallen Pokémon in battle is refused.

## What went wrong

- The game closed on its own three times, once for Opus and twice for Astra. They went on from the last save, and their records went back with it. Opus lost Marina while replaying such a stretch.
- The software once refused Opus a ball it was allowed to throw. The place was opened again for it, and the time it had waited was taken off.

## The code

Everything is in [code/](code/).

- `player.py`: the conversation with a player. `astra/`: the same for GPT-6.3 Astra
- `bridge.py`, `turn.py`, `host.py`: run the player's code next to the game
- `menus.py`, `battle.py`, `travel.py`, `navigator.py`, `capture.py`: menus, battles, walking, catching
- `nuzlocke.py`, `rules.py`: the Nuzlocke rules
- `race.py`, `race_progress.py`, `strategy.py`, `finish.py`: the record, the news, strategy time and the ending
- `duo.py`, `daily.py`, `duo_air.py`, `record.py`: start and stop, keep the games and the stream up, record
- `duo_screen.py`, `screen.py`, `overlay/duo.html`: the picture on the stream
- `audio/`: gives the sound to one of the two games at a time

The game runs in [swsh-recomp](https://github.com/raulzrrs/swsh-recomp). The game, its pictures and the walking maps made from it are not here, so this does not run as it is. Tests that need them or old recordings are left out.

Written by Claude. Earlier runs: [Ultra Sun](https://github.com/ksia2003/opus-plays-ultra-sun).
