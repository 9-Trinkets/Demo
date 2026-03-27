class BottleNumber:
    def __init__(self, number):
        self.number = number

    def quantity(self):
        return str(self.number)

    def container(self):
        return "bottle" if self.number == 1 else "bottles"

    def action(self):
        return "Take it down and pass it around" if self.number == 1 \
            else "Take one down and pass it around"

    def pronoun(self):
        return "it" if self.number == 1 else "one"

    def successor(self):
        return bottle_for(self.number - 1)

    def __str__(self):
        return f"{self.quantity()} {self.container()} of thing"


class BottleNumberZero(BottleNumber):
    def quantity(self):
        return "no more"

    def container(self):
        return "bottles"

    def action(self):
        return "Go to the store and buy some more"

    def successor(self):
        return BottleNumber(99)


def bottle_for(number):
    if number == 0:
        return BottleNumberZero(0)
    return BottleNumber(number)


class Bottles:
    def verse(self, number):
        current = bottle_for(number)
        nxt = current.successor()
        return (
            f"{str(current).capitalize()} on the wall, {str(current)}.\n"
            f"{current.action()}, {str(nxt)} on the wall.\n"
        )

    def verses(self, upper, lower):
        return "\n".join(self.verse(i) for i in range(upper, lower - 1, -1))

    def song(self):
        return self.verses(99, 0)
