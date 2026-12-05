"""What runs when you start the package with ``python -m forgequest``.

Python looks for a file with this exact name when it is asked to run a
package, the same way it looks for ``__init__.py`` when one is imported.
"""

from .game import main

if __name__ == "__main__":
    main()
