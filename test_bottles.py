"""Tests for the 99 Bottles of Thing implementation."""

import pytest

from bottles import BottleNumber, BottleNumberOne, BottleNumberZero, BottleSong


class TestBottleNumber:
    def test_for_number_returns_base_for_regular(self):
        assert type(BottleNumber.for_number(5)) is BottleNumber

    def test_for_number_returns_one_for_1(self):
        assert isinstance(BottleNumber.for_number(1), BottleNumberOne)

    def test_for_number_returns_zero_for_0(self):
        assert isinstance(BottleNumber.for_number(0), BottleNumberZero)

    def test_quantity_for_regular(self):
        assert BottleNumber.for_number(6).quantity() == "6"

    def test_quantity_for_zero(self):
        assert BottleNumber.for_number(0).quantity() == "no more"

    def test_container_plural(self):
        assert BottleNumber.for_number(6).container("thing") == "bottles of thing"

    def test_container_singular(self):
        assert BottleNumber.for_number(1).container("thing") == "bottle of thing"

    def test_container_zero_is_plural(self):
        assert BottleNumber.for_number(0).container("thing") == "bottles of thing"

    def test_successor_regular(self):
        assert BottleNumber.for_number(6).successor() == 5

    def test_successor_one(self):
        assert BottleNumber.for_number(1).successor() == 0

    def test_successor_zero_wraps(self):
        assert BottleNumber.for_number(0).successor() == 99

    def test_pronoun_regular(self):
        assert BottleNumber.for_number(6).pronoun() == "one"

    def test_pronoun_one(self):
        assert BottleNumber.for_number(1).pronoun() == "it"


class TestBottleSongVerse:
    def setup_method(self):
        self.song = BottleSong(noun="thing")

    def test_verse_99(self):
        expected = (
            "99 bottles of thing on the wall, 99 bottles of thing.\n"
            "Take one down and pass it around, 98 bottles of thing on the wall.\n"
        )
        assert self.song.verse(99) == expected

    def test_verse_98(self):
        expected = (
            "98 bottles of thing on the wall, 98 bottles of thing.\n"
            "Take one down and pass it around, 97 bottles of thing on the wall.\n"
        )
        assert self.song.verse(98) == expected

    def test_verse_3(self):
        expected = (
            "3 bottles of thing on the wall, 3 bottles of thing.\n"
            "Take one down and pass it around, 2 bottles of thing on the wall.\n"
        )
        assert self.song.verse(3) == expected

    def test_verse_2(self):
        expected = (
            "2 bottles of thing on the wall, 2 bottles of thing.\n"
            "Take one down and pass it around, 1 bottle of thing on the wall.\n"
        )
        assert self.song.verse(2) == expected

    def test_verse_1(self):
        expected = (
            "1 bottle of thing on the wall, 1 bottle of thing.\n"
            "Take it down and pass it around, no more bottles of thing on the wall.\n"
        )
        assert self.song.verse(1) == expected

    def test_verse_0(self):
        expected = (
            "No more bottles of thing on the wall, no more bottles of thing.\n"
            "Go to the store and buy some more, 99 bottles of thing on the wall.\n"
        )
        assert self.song.verse(0) == expected

    def test_verse_uses_default_noun_beer(self):
        beer_song = BottleSong()
        verse = beer_song.verse(2)
        assert "beer" in verse

    def test_verse_uses_custom_noun(self):
        soda_song = BottleSong(noun="soda")
        verse = soda_song.verse(5)
        assert "soda" in verse
        assert "beer" not in verse


class TestBottleSongVerses:
    def setup_method(self):
        self.song = BottleSong(noun="thing")

    def test_verses_99_to_98(self):
        expected = (
            "99 bottles of thing on the wall, 99 bottles of thing.\n"
            "Take one down and pass it around, 98 bottles of thing on the wall.\n"
            "\n"
            "98 bottles of thing on the wall, 98 bottles of thing.\n"
            "Take one down and pass it around, 97 bottles of thing on the wall.\n"
        )
        assert self.song.verses(99, 98) == expected

    def test_verses_2_to_0(self):
        expected = (
            "2 bottles of thing on the wall, 2 bottles of thing.\n"
            "Take one down and pass it around, 1 bottle of thing on the wall.\n"
            "\n"
            "1 bottle of thing on the wall, 1 bottle of thing.\n"
            "Take it down and pass it around, no more bottles of thing on the wall.\n"
            "\n"
            "No more bottles of thing on the wall, no more bottles of thing.\n"
            "Go to the store and buy some more, 99 bottles of thing on the wall.\n"
        )
        assert self.song.verses(2, 0) == expected

    def test_verses_single(self):
        assert self.song.verses(5, 5) == self.song.verse(5)


class TestBottleSongFull:
    def setup_method(self):
        self.song = BottleSong(noun="thing")

    def test_song_starts_with_verse_99(self):
        assert self.song.song().startswith(
            "99 bottles of thing on the wall, 99 bottles of thing."
        )

    def test_song_ends_with_verse_0(self):
        assert self.song.song().endswith(
            "Go to the store and buy some more, 99 bottles of thing on the wall.\n"
        )

    def test_song_contains_100_verses(self):
        # 100 verses (99 down to 0), separated by blank lines: 100 verses
        verses = self.song.song().split("\n\n")
        assert len(verses) == 100

    def test_song_verse_order_descending(self):
        song_text = self.song.song()
        pos_99 = song_text.index("99 bottles")
        pos_50 = song_text.index("50 bottles")
        pos_1 = song_text.index("1 bottle of thing on the wall, 1 bottle")
        assert pos_99 < pos_50 < pos_1
