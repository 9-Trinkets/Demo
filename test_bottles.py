import pytest
from bottles import Bottles


@pytest.fixture
def bottles():
    return Bottles()


class TestVerse:
    def test_verse_99(self, bottles):
        expected = (
            "99 bottles of thing on the wall, 99 bottles of thing.\n"
            "Take one down and pass it around, 98 bottles of thing on the wall.\n"
        )
        assert bottles.verse(99) == expected

    def test_verse_3(self, bottles):
        expected = (
            "3 bottles of thing on the wall, 3 bottles of thing.\n"
            "Take one down and pass it around, 2 bottles of thing on the wall.\n"
        )
        assert bottles.verse(3) == expected

    def test_verse_2(self, bottles):
        expected = (
            "2 bottles of thing on the wall, 2 bottles of thing.\n"
            "Take one down and pass it around, 1 bottle of thing on the wall.\n"
        )
        assert bottles.verse(2) == expected

    def test_verse_1(self, bottles):
        expected = (
            "1 bottle of thing on the wall, 1 bottle of thing.\n"
            "Take it down and pass it around, no more bottles of thing on the wall.\n"
        )
        assert bottles.verse(1) == expected

    def test_verse_0(self, bottles):
        expected = (
            "No more bottles of thing on the wall, no more bottles of thing.\n"
            "Go to the store and buy some more, 99 bottles of thing on the wall.\n"
        )
        assert bottles.verse(0) == expected


class TestVerses:
    def test_verses_99_to_98(self, bottles):
        expected = (
            "99 bottles of thing on the wall, 99 bottles of thing.\n"
            "Take one down and pass it around, 98 bottles of thing on the wall.\n"
            "\n"
            "98 bottles of thing on the wall, 98 bottles of thing.\n"
            "Take one down and pass it around, 97 bottles of thing on the wall.\n"
        )
        assert bottles.verses(99, 98) == expected

    def test_verses_3_to_1(self, bottles):
        expected = (
            "3 bottles of thing on the wall, 3 bottles of thing.\n"
            "Take one down and pass it around, 2 bottles of thing on the wall.\n"
            "\n"
            "2 bottles of thing on the wall, 2 bottles of thing.\n"
            "Take one down and pass it around, 1 bottle of thing on the wall.\n"
            "\n"
            "1 bottle of thing on the wall, 1 bottle of thing.\n"
            "Take it down and pass it around, no more bottles of thing on the wall.\n"
        )
        assert bottles.verses(3, 1) == expected

    def test_verses_2_to_0(self, bottles):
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
        assert bottles.verses(2, 0) == expected


class TestSong:
    def test_song_starts_with_verse_99(self, bottles):
        song = bottles.song()
        assert song.startswith(
            "99 bottles of thing on the wall, 99 bottles of thing.\n"
        )

    def test_song_ends_with_verse_0(self, bottles):
        song = bottles.song()
        assert song.endswith(
            "No more bottles of thing on the wall, no more bottles of thing.\n"
            "Go to the store and buy some more, 99 bottles of thing on the wall.\n"
        )

    def test_song_has_100_verses(self, bottles):
        song = bottles.song()
        # 100 verses (99 down to 0) separated by blank lines = 99 blank lines
        verses = song.split("\n\n")
        assert len(verses) == 100
