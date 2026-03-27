class Bottles:
    """Generates lyrics for '99 Bottles of Thing on the Wall'."""

    def verse(self, number: int) -> str:
        if number > 1:
            return (
                f"{number} bottles of thing on the wall, "
                f"{number} bottles of thing.\n"
                f"Take one down and pass it around, "
                f"{number - 1} {'bottle' if number - 1 == 1 else 'bottles'} of thing on the wall.\n"
            )
        if number == 1:
            return (
                "1 bottle of thing on the wall, 1 bottle of thing.\n"
                "Take it down and pass it around, "
                "no more bottles of thing on the wall.\n"
            )
        # number == 0
        return (
            "No more bottles of thing on the wall, no more bottles of thing.\n"
            "Go to the store and buy some more, "
            "99 bottles of thing on the wall.\n"
        )

    def verses(self, high: int, low: int) -> str:
        return "\n".join(self.verse(n) for n in range(high, low - 1, -1))

    def song(self) -> str:
        return self.verses(99, 0)
