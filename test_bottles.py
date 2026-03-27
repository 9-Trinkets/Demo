import pytest
from bottles import Bottles, BottleNumber, BottleNumberZero, bottle_for


class TestBottleNumber:
    def test_quantity(self):
        assert BottleNumber(99).quantity() == "99"

    def test_quantity_one(self):
        assert BottleNumber(1).quantity() == "1"

    def test_container_plural(self):
        assert BottleNumber(99).container() == "bottles"

    def test_container_singular(self):
        assert BottleNumber(1).container() == "bottle"

    def test_action_regular(self):
        assert BottleNumber(99).action() == "Take one down and pass it around"

    def test_action_one(self):
        assert BottleNumber(1).action() == "Take it down and pass it around"

    def test_str_plural(self):
        assert str(BottleNumber(99)) == "99 bottles of thing"

    def test_str_singular(self):
        assert str(BottleNumber(1)) == "1 bottle of thing"

    def test_successor(self):
        assert BottleNumber(5).successor().number == 4

    def test_successor_one(self):
        assert BottleNumber(1).successor().number == 0


class TestBottleNumberZero:
    def test_quantity(self):
        assert BottleNumberZero(0).quantity() == "no more"

    def test_container(self):
        assert BottleNumberZero(0).container() == "bottles"

    def test_action(self):
        assert BottleNumberZero(0).action() == "Go to the store and buy some more"

    def test_successor_wraps_to_99(self):
        assert BottleNumberZero(0).successor().number == 99

    def test_str(self):
        assert str(BottleNumberZero(0)) == "no more bottles of thing"


class TestBottleFor:
    def test_returns_bottle_number_for_positive(self):
        assert isinstance(bottle_for(5), BottleNumber)

    def test_returns_bottle_number_zero_for_zero(self):
        assert isinstance(bottle_for(0), BottleNumberZero)


class TestBottlesVerse:
    def setup_method(self):
        self.bottles = Bottles()

    def test_verse_99(self):
        expected = (
            "99 bottles of thing on the wall, 99 bottles of thing.\n"
            "Take one down and pass it around, 98 bottles of thing on the wall.\n"
        )
        assert self.bottles.verse(99) == expected

    def test_verse_2(self):
        expected = (
            "2 bottles of thing on the wall, 2 bottles of thing.\n"
            "Take one down and pass it around, 1 bottle of thing on the wall.\n"
        )
        assert self.bottles.verse(2) == expected

    def test_verse_1(self):
        expected = (
            "1 bottle of thing on the wall, 1 bottle of thing.\n"
            "Take it down and pass it around, no more bottles of thing on the wall.\n"
        )
        assert self.bottles.verse(1) == expected

    def test_verse_0(self):
        expected = (
            "No more bottles of thing on the wall, no more bottles of thing.\n"
            "Go to the store and buy some more, 99 bottles of thing on the wall.\n"
        )
        assert self.bottles.verse(0) == expected


class TestBottlesVerses:
    def setup_method(self):
        self.bottles = Bottles()

    def test_verses_range(self):
        expected = (
            "99 bottles of thing on the wall, 99 bottles of thing.\n"
            "Take one down and pass it around, 98 bottles of thing on the wall.\n"
            "\n"
            "98 bottles of thing on the wall, 98 bottles of thing.\n"
            "Take one down and pass it around, 97 bottles of thing on the wall.\n"
        )
        assert self.bottles.verses(99, 98) == expected

    def test_verses_single(self):
        assert self.bottles.verses(5, 5) == self.bottles.verse(5)


class TestBottlesSong:
    def setup_method(self):
        self.bottles = Bottles()
        self.song = self.bottles.song()

    def test_starts_at_99(self):
        assert self.song.startswith("99 bottles of thing on the wall")

    def test_ends_with_verse_0(self):
        assert self.song.endswith(
            "Go to the store and buy some more, 99 bottles of thing on the wall.\n"
        )

    def test_has_100_verses(self):
        verses = self.song.strip().split("\n\n")
        assert len(verses) == 100

    def test_verse_1_transition(self):
        assert "Take it down and pass it around, no more bottles of thing on the wall." \
            in self.song
