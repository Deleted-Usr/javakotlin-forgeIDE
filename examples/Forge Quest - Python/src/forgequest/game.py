"""The game itself: where you are, what you carry, and what each command does.

The docstrings in this file use the Google style: ``Args:``, ``Returns:``
and ``Raises:`` headings with indented entries. Forge shows them rendered.
"""

from .parser import Drop, Go, Help, Inventory, Light, Look, Quit, Take, Unknown, parse
from .world import Room, build_world

PROMPT = "> "

#: What the forge needs before it will light.
FORGE_NEEDS = ("coal", "flint", "bellows")

HELP = """Commands:
  go north (or just north, or n)   move: north, south, east, west, up, down
  look                             describe the room again
  take <thing> / drop <thing>      pick something up, or put it down
  inventory (or i)                 list what you carry
  light forge                      try to light the forge
  quit                             stop playing"""


class GameOver(Exception):
    """Raised to end the game, whether the player won or not.

    Raising an exception jumps straight out of whatever the game is doing,
    all the way back to the loop in :func:`main`, which catches it.

    Args:
        message: What to tell the player.
        won: True if the forge was lit.
    """

    def __init__(self, message: str, won: bool = False) -> None:
        super().__init__(message)
        self.won = won


class Game:
    """One play-through of Forge Quest.

    Attributes:
        rooms (dict): Every room, keyed by name.
        current (Room): Where the player is standing.
        inventory (list): What the player is carrying.
        turns (int): How many commands have been played.
    """

    def __init__(self) -> None:
        self.rooms = build_world()
        self.current: Room = self.rooms["square"]
        self.inventory: list[str] = []
        self.turns = 0

    def handle(self, text: str) -> str:
        """Play one command and describe what happened.

        Args:
            text: One line typed by the player.

        Returns:
            str: What to print in reply.

        Raises:
            GameOver: When the game ends, by winning, falling or quitting.
        """
        self.turns += 1

        # A class pattern such as `Go(direction)` matches a Go command and
        # takes its `direction` field out, all in one step.
        match parse(text):
            case Go(direction):
                return self.go(direction)
            case Take(item):
                return self.take(item)
            case Drop(item):
                return self.drop(item)
            case Look():
                return self.describe()
            case Inventory():
                return self.describe_inventory()
            case Light():
                return self.light()
            case Help():
                return HELP
            case Quit():
                raise GameOver("You leave the village to the snow.")
            case Unknown(""):
                return "Say something! Type help to see what you can do."
            case Unknown(words):
                return f"I don't know how to \"{words}\". Type help for a list of commands."

    def go(self, direction) -> str:
        """Walk through an exit, if there is one that way.

        Args:
            direction (Direction): Which way to go.

        Returns:
            str: The new room's description, or why you could not go.

        Raises:
            GameOver: If you walk into a dark room without a light.
        """
        destination = self.current.exits.get(direction)
        if destination is None:
            return f"You can't go {direction.value} from here."

        room = self.rooms[destination]
        if room.dark and "lantern" not in self.inventory:
            raise GameOver("You step into the pitch-black mine, miss your footing and fall. Ouch.")

        self.current = room
        return self.describe()

    def take(self, item: str) -> str:
        """Move an item from the room into your inventory.

        Args:
            item: The item's name.

        Returns:
            str: What happened.
        """
        if item not in self.current.items:
            return f"There is no {item} here."

        self.current.items.remove(item)
        self.inventory.append(item)
        return f"You take the {item}."

    def drop(self, item: str) -> str:
        """Leave an item in the room you are in.

        Args:
            item: The item's name.

        Returns:
            str: What happened.
        """
        if item not in self.inventory:
            return f"You aren't carrying a {item}."

        self.inventory.remove(item)
        self.current.items.append(item)
        return f"You drop the {item}."

    def light(self) -> str:
        """Try to light the forge: the way to win.

        Returns:
            str: What is still missing.

        Raises:
            GameOver: With ``won=True``, once the forge is lit.
        """
        if self.current is not self.rooms["smithy"]:
            return "There's nothing here to light."

        missing = [item for item in FORGE_NEEDS if item not in self.inventory]
        if missing:
            return f"The forge won't light yet. You still need: {', '.join(missing)}."

        raise GameOver(
            f"You heap on the coal, strike the flint and work the bellows.\n"
            f"The forge roars into life! You won in {self.turns} turns.",
            won=True,
        )

    def describe(self) -> str:
        """The current room's name, description, items and exits."""
        room = self.current
        lines = [f"== {room.name} ==", room.description]

        if room.items:
            lines.append(f"You see: {', '.join(room.items)}.")

        exits = ", ".join(direction.value for direction in room.exits)
        lines.append(f"Exits: {exits}.")

        return "\n".join(lines)

    def describe_inventory(self) -> str:
        """What the player is carrying."""
        if not self.inventory:
            return "You are carrying nothing."

        return f"You are carrying: {', '.join(self.inventory)}."


def main() -> None:
    """Play a game in the console until it ends."""
    game = Game()

    print("FORGE QUEST")
    print("The village forge has gone cold. Light it again before winter sets in.")
    print("Type help for a list of commands.\n")
    print(game.describe())

    while True:
        try:
            text = input(PROMPT)
        except EOFError:
            # Input was closed (Forge's Stop button, or Ctrl+D in a terminal).
            print()
            return

        try:
            print(game.handle(text))
        except GameOver as ending:
            print(ending)
            print("Thanks for playing!" if ending.won else "Game over. Run it again to have another go.")
            return
