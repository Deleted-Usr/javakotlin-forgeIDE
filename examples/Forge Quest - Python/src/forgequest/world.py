"""The rooms of Forge Quest and the paths between them.

The docstrings in this file use the NumPy style: a heading, a line of
dashes, then one entry per line. Forge shows them rendered, like the
other two styles in ``parser.py`` and ``game.py``.
"""

from dataclasses import dataclass, field
from enum import Enum


class Direction(Enum):
    """A way out of a room.

    Each value is the word the player types, so ``Direction("north")``
    finds the right member.
    """

    NORTH = "north"
    SOUTH = "south"
    EAST = "east"
    WEST = "west"
    UP = "up"
    DOWN = "down"

    @classmethod
    def from_word(cls, word: str) -> "Direction | None":
        """Find the direction a word means.

        Parameters
        ----------
        word : str
            What the player typed, such as ``north`` or just ``n``.

        Returns
        -------
        Direction or None
            The matching direction, or ``None`` if the word is not one.
        """
        for direction in cls:
            if word in (direction.value, direction.value[0]):
                return direction

        return None


@dataclass
class Room:
    """One place the player can stand.

    A ``@dataclass`` writes ``__init__`` for you from the fields below, so
    ``Room("Smithy", "...")`` works without any more code.

    Attributes
    ----------
    name : str
        Shown as the heading when you enter.
    description : str
        Shown under the heading.
    exits : dict
        Maps each ``Direction`` to the key of the room it leads to.
    items : list
        What is lying here and can be picked up.
    dark : bool
        Whether you need a lantern to come in safely.
    """

    name: str
    description: str
    exits: dict[Direction, str] = field(default_factory=dict)
    items: list[str] = field(default_factory=list)
    dark: bool = False


def build_world() -> dict[str, Room]:
    """Create every room, ready for a new game.

    A new set of rooms is made each time, so items taken in one game are
    back in their places in the next.

    Returns
    -------
    dict
        Every room, keyed by a short name such as ``"smithy"``.
    """
    return {
        "square": Room(
            "Village Square",
            "Snow drifts across the empty square. The smithy stands to the north,\n"
            "a woodshed to the east and the old well to the south. To the west, a\n"
            "sign beside the mine reads: DO NOT ENTER WITHOUT A LIGHT.",
            exits={
                Direction.NORTH: "smithy",
                Direction.EAST: "woodshed",
                Direction.SOUTH: "well",
                Direction.WEST: "mine",
            },
        ),
        "smithy": Room(
            "The Smithy",
            "The great forge sits cold and grey. It needs coal to burn, a flint to\n"
            "start it, and bellows to bring it to life. A ladder leads up to the loft.",
            exits={Direction.SOUTH: "square", Direction.UP: "loft"},
        ),
        "loft": Room(
            "The Loft",
            "Dusty tools hang from the rafters. Something leathery is folded in the corner.",
            exits={Direction.DOWN: "smithy"},
            items=["bellows"],
        ),
        "woodshed": Room(
            "The Woodshed",
            "Stacked logs line the walls. A lantern hangs from a nail by the door.",
            exits={Direction.WEST: "square"},
            items=["lantern"],
        ),
        "well": Room(
            "The Old Well",
            "A bucket rests on the stone rim. Something glints inside it.",
            exits={Direction.NORTH: "square"},
            items=["flint"],
        ),
        "mine": Room(
            "The Mine",
            "Your lantern lights up black seams in the rock. A pile of coal waits\n"
            "beside an abandoned cart.",
            exits={Direction.EAST: "square"},
            items=["coal"],
            dark=True,
        ),
    }
