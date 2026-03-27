class Bottles:
    def verse(self, number):
        if number > 1:
            return (
                f"{number} bottles of thing on the wall, "
                f"{number} bottles of thing.\n"
                f"Take one down and pass it around, "
                f"{number - 1} bottle{'s' if number - 1 != 1 else ''} of thing on the wall.\n"
            )
        elif number == 1:
            return (
                "1 bottle of thing on the wall, "
                "1 bottle of thing.\n"
                "Take it down and pass it around, "
                "no more bottles of thing on the wall.\n"
            )
        else:
            return (
                "No more bottles of thing on the wall, "
                "no more bottles of thing.\n"
                "Go to the store and buy some more, "
                "99 bottles of thing on the wall.\n"
            )

    def verses(self, high, low):
        return "\n".join(self.verse(i) for i in range(high, low - 1, -1))

    def song(self):
        return self.verses(99, 0)
