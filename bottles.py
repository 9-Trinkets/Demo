class Bottles:
    """Generate lyrics for '99 Bottles of Thing'."""

    def verse(self, number):
        if number == 0:
            return (
                "No more bottles of thing on the wall, "
                "no more bottles of thing.\n"
                "Go to the store and buy some more, "
                "99 bottles of thing on the wall.\n"
            )
        if number == 1:
            return (
                "1 bottle of thing on the wall, "
                "1 bottle of thing.\n"
                "Take it down and pass it around, "
                "no more bottles of thing on the wall.\n"
            )
        return (
            f"{number} bottles of thing on the wall, "
            f"{number} bottles of thing.\n"
            f"Take one down and pass it around, "
            f"{number - 1} {'bottle' if number - 1 == 1 else 'bottles'} "
            f"of thing on the wall.\n"
        )

    def verses(self, start, stop):
        return "\n".join(self.verse(n) for n in range(start, stop - 1, -1))

    def lyrics(self):
        return self.verses(99, 0)
