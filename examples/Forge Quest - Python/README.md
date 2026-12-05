# Forge Quest

Forge Quest is a small text adventure played in ForgeIDE's console. The
village forge has gone cold, and you need to find coal, a flint and a pair of
bellows to light it again before winter sets in.

It uses only Python's standard library, so the only requirement is Python
3.10 or newer (the game uses `match`, which arrived in 3.10). On Windows,
install it from [python.org](https://www.python.org) and tick **Add
python.exe to PATH**.

## Open and run it

1. Launch ForgeIDE and choose **File > Open Project...**.
2. Select the `Forge Quest - Python` directory.
3. Pick a run configuration from the toolbar and press **Run**:
   - **Play** starts the game. Type commands into the console and press Enter.
   - **Tests** runs the tests in `src/forgequest/tests/test_game.py`.

There is nothing to compile: Python reads the `.py` files and runs them
straight away. **Build** still does something useful, though: it runs
`python -m compileall`, which checks every file for syntax errors without
running any of them.

## How to play

Type `help` in the game for the full list. The short version:

- **north**, **south**, **east**, **west**, **up**, **down** (or `n`, `s`, ...) to move
- **look** to see the room again
- **take** _thing_ and **drop** _thing_
- **inventory** (or `i`) to see what you carry
- **light forge** once you have everything
- **quit** to stop

Read the sign in the village square before you go exploring.

## What Forge is running

Look at the first line in the console when you press Run. It is the exact
command Forge started:

```text
python -u -m forgequest
PYTHONPATH includes ...\src, so Python can find forgequest.
```

- **`-m forgequest`** runs the *package* `forgequest` rather than one file.
  Python finds `src/forgequest/__main__.py` and runs that. This is set by
  **Run as: Module** in the run configuration.
- **`PYTHONPATH`** tells Python where to look for `forgequest`. `-m` searches
  Python's import path, and the `src` folder is not on it until Forge adds it.
- **`-u`** stops Python saving up its output. Without it, the `> ` prompt
  would only appear after you had already answered it.

If the project has a virtual environment in `.venv`, Forge uses its Python
instead, and the console shows its full path. This game does not need one,
but you can see it happen: run `python -m venv .venv` in the project folder
and press Run again.

## Try this

1. **See why `-m` matters.** Open the **Tests** run configuration and switch
   **Run as** to **Script**. Run it, and Python stops at the first line with
   `attempted relative import with no known parent package`. The `from ..game
   import ...` imports only work when Python knows the file belongs to a
   package, and running it as a module is how it knows. Switch it back.
2. **Add a room.** In `world.py`, copy the `"woodshed"` entry, give it a new
   key and description, and add an exit to it from another room (and back).
   Play again and walk into it.
3. **Add a command.** Add a `case` to `parse` in `parser.py`, such as
   `case ["read", "sign"]:`, return a new command class for it, and handle
   that class in `Game.handle`. Python checks the `case` lines from top to
   bottom, so put yours above `case _:`, which matches anything.
4. **Break a test.** Change a direction word in `world.py` and run **Tests**
   to see which test notices.

## Where to look

The game is a package in `src/forgequest`, split so that each file has one
job. Each file's docstrings are written in a different one of Python's three
common styles, and Forge shows all three rendered: click the toggle beside a
docstring to switch between the rendered view and the source.

- `world.py`: the map. `Direction` is an `Enum`, and `Room` is a
  `@dataclass`, which writes `__init__` for you from its fields. Docstrings
  in the **NumPy** style.
- `parser.py`: turns a line of input into a command with `match` and `case`.
  Each command is a small frozen dataclass. Docstrings in the
  **reStructuredText** (Sphinx) style.
- `game.py`: the game loop and its state. `Game.handle` uses `match` again,
  this time with class patterns such as `case Go(direction):`. Winning and
  losing both end the game by raising `GameOver`, an exception the loop in
  `main` catches. Docstrings in the **Google** style.
- `__main__.py`: what `python -m forgequest` runs.
- `tests/test_game.py`: `unittest` tests, including one that plays through
  the whole game.
