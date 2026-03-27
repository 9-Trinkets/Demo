"""
99 Bottles of Thing

A generalized implementation of the "99 Bottles of Beer on the Wall" song
where the noun ("thing") is configurable.
"""


class BottleNumber:
    """Represents a bottle count and knows how to phrase itself."""

    def __init__(self, number: int):
        self.number = number

    @classmethod
    def for_number(cls, number: int) -> "BottleNumber":
        """Factory: returns the appropriate BottleNumber subclass."""
        if number == 0:
            return BottleNumberZero(number)
        if number == 1:
            return BottleNumberOne(number)
        return cls(number)

    def quantity(self) -> str:
        return str(self.number)

    def container(self, noun: str) -> str:
        return f"bottles of {noun}"

    def pronoun(self) -> str:
        return "one"

    def successor(self) -> int:
        return self.number - 1

    def action(self, noun: str) -> str:
        next_bottle = BottleNumber.for_number(self.successor())
        return (
            f"Take {self.pronoun()} down and pass it around, "
            f"{next_bottle.quantity()} {next_bottle.container(noun)} on the wall."
        )


class BottleNumberZero(BottleNumber):
    def quantity(self) -> str:
        return "no more"

    def container(self, noun: str) -> str:
        return f"bottles of {noun}"

    def successor(self) -> int:
        return 99

    def action(self, noun: str) -> str:
        next_bottle = BottleNumber.for_number(self.successor())
        return (
            f"Go to the store and buy some more, "
            f"{next_bottle.quantity()} {next_bottle.container(noun)} on the wall."
        )


class BottleNumberOne(BottleNumber):
    def container(self, noun: str) -> str:
        return f"bottle of {noun}"

    def pronoun(self) -> str:
        return "it"


class BottleSong:
    """Generates the lyrics to the 99 Bottles of Thing song."""

    def __init__(self, noun: str = "beer"):
        self.noun = noun

    def verse(self, number: int) -> str:
        """Return the lyrics for a single verse."""
        bottle = BottleNumber.for_number(number)
        line1 = (
            f"{bottle.quantity().capitalize()} {bottle.container(self.noun)} on the wall, "
            f"{bottle.quantity()} {bottle.container(self.noun)}."
        )
        line2 = bottle.action(self.noun)
        return f"{line1}\n{line2}\n"

    def verses(self, start: int, stop: int) -> str:
        """Return lyrics for a range of verses (start down to stop, inclusive)."""
        return "\n".join(self.verse(n) for n in range(start, stop - 1, -1))

    def song(self) -> str:
        """Return the complete song (verses 99 down to 0)."""
        return self.verses(99, 0)
