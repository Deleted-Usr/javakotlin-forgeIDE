"""Checks that commands are understood and that the game can be won.

``..`` in the imports means "the package above this one", which is why this
file has to be run as a module (``python -m forgequest.tests.test_game``)
rather than as a script. Try switching the "Tests" run configuration to
Script to see the error Python gives otherwise.
"""

import unittest

from ..game import Game, GameOver
from ..parser import Go, Look, Take, Unknown, parse
from ..world import Direction


class TestParser(unittest.TestCase):
    def test_directions(self) -> None:
        self.assertEqual(parse("go north"), Go(Direction.NORTH))
        self.assertEqual(parse("north"), Go(Direction.NORTH))
        self.assertEqual(parse("N"), Go(Direction.NORTH))

    def test_items(self) -> None:
        self.assertEqual(parse("take lantern"), Take("lantern"))
        self.assertEqual(parse("get lantern"), Take("lantern"))

    def test_short_forms(self) -> None:
        self.assertEqual(parse("l"), Look())

    def test_unknown(self) -> None:
        self.assertEqual(parse("dance wildly"), Unknown("dance wildly"))


class TestGame(unittest.TestCase):
    def play(self, game: Game, *commands: str) -> None:
        for command in commands:
            game.handle(command)

    def test_dark_mine_without_lantern(self) -> None:
        with self.assertRaises(GameOver) as ending:
            Game().handle("west")

        self.assertFalse(ending.exception.won)

    def test_forge_needs_everything(self) -> None:
        game = Game()
        self.play(game, "north")

        self.assertIn("coal, flint, bellows", game.handle("light forge"))

    def test_winning(self) -> None:
        game = Game()
        self.play(
            game,
            "east", "take lantern", "west",
            "west", "take coal", "east",
            "south", "take flint", "north",
            "north", "up", "take bellows", "down",
        )

        with self.assertRaises(GameOver) as ending:
            game.handle("light forge")

        self.assertTrue(ending.exception.won)


if __name__ == "__main__":
    unittest.main()
