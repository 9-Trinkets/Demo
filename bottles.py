class BottleNumber:
    def __init__(self, number):
        self.number = number

    def quantity(self):
        return str(self.number)

    def container(self):
        return "bottle"

    def action(self):
        return f"Take {self.pronoun()} down and pass it around"

    def pronoun(self):
        return "one"

    def successor(self):
        return BottleNumber.for_number(self.number - 1)

    @staticmethod
    def for_number(number):
        if number == 0:
            return BottleNumber0(number)
        elif number == 1:
            return BottleNumber1(number)
        else:
            return BottleNumber(number)


class BottleNumber0(BottleNumber):
    def quantity(self):
        return "no more"

    def action(self):
        return "Go to the store and buy some more"

    def successor(self):
        return BottleNumber.for_number(99)


class BottleNumber1(BottleNumber):
    def pronoun(self):
        return "it"


class Bottles:
    def verse(self, number):
        bottle = BottleNumber.for_number(number)
        next_bottle = bottle.successor()
        return (
            f"{bottle.quantity().capitalize()} {bottle.container()}"
            + ("s" if bottle.quantity() != "1" else "")
            + f" of thing on the wall, "
            + f"{bottle.quantity()} {bottle.container()}"
            + ("s" if bottle.quantity() != "1" else "")
            + f" of thing.\n"
            + f"{bottle.action()}, "
            + f"{next_bottle.quantity()} {next_bottle.container()}"
            + ("s" if next_bottle.quantity() != "1" else "")
            + f" of thing on the wall.\n"
        )

    def verses(self, upper, lower):
        return "\n".join(self.verse(i) for i in range(upper, lower - 1, -1))

    def song(self):
        return self.verses(99, 0)
