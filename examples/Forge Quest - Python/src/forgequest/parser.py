"""Turns what the player types into a command the game understands.

The docstrings in this file use the reStructuredText (Sphinx) style:
``:param name:`` and ``:returns:`` fields. Forge shows them rendered.
"""

from dataclasses import dataclass

from .world import Direction


# Each command is a tiny class. The game can then ask "which command is
# this?" with ``match``, and Python checks the fields for it.

@dataclass(frozen=True)
class Go:
    """Walk through an exit."""

    direction: Direction


@dataclass(frozen=True)
class Take:
    """Pick something up."""

    item: str


@dataclass(frozen=True)
class Drop:
    """Put something down."""

    item: str


@dataclass(frozen=True)
class Look:
    """Describe the room again."""


@dataclass(frozen=True)
class Inventory:
    """List what you are carrying."""


@dataclass(frozen=True)
class Light:
    """Try to light the forge."""


@dataclass(frozen=True)
class Help:
    """List the commands."""


@dataclass(frozen=True)
class Quit:
    """Stop playing."""


@dataclass(frozen=True)
class Unknown:
    """Anything the parser could not make sense of."""

    text: str


Command = Go | Take | Drop | Look | Inventory | Light | Help | Quit | Unknown


def parse(text: str) -> Command:
    """Work out which command a line of input is.

    ``match`` compares the list of words against each ``case`` in turn, and
    the first one whose shape fits wins. ``case ["take", item]`` only fits a
    list of exactly two words starting with "take", and it puts the second
    word in ``item`` for you.

    :param text: one line as the player typed it, such as ``"go north"``
    :returns: the command, or :class:`Unknown` if nothing fits
    """
    words = text.lower().split()

    match words:
        case ["go" | "walk", word] if Direction.from_word(word):
            return Go(Direction.from_word(word))
        case [word] if Direction.from_word(word):
            return Go(Direction.from_word(word))
        case ["take" | "get", item]:
            return Take(item)
        case ["drop", item]:
            return Drop(item)
        case ["look"] | ["l"]:
            return Look()
        case ["inventory"] | ["i"]:
            return Inventory()
        case ["light"] | ["light", "forge"]:
            return Light()
        case ["help"] | ["?"]:
            return Help()
        case ["quit"] | ["exit"]:
            return Quit()
        case _:
            return Unknown(text.strip())
