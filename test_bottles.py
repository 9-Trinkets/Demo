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

    def test_verse_generic(self, bottles):
        expected = (
            "3 bottles of thing on the wall, 3 bottles of thing.\n"
            "Take one down and pass it around, 2 bottles of thing on the wall.\n"
        )
        assert bottles.verse(3) == expected

    def test_verse_two(self, bottles):
        expected = (
            "2 bottles of thing on the wall, 2 bottles of thing.\n"
            "Take one down and pass it around, 1 bottle of thing on the wall.\n"
        )
        assert bottles.verse(2) == expected

    def test_verse_one(self, bottles):
        expected = (
            "1 bottle of thing on the wall, 1 bottle of thing.\n"
            "Take it down and pass it around, no more bottles of thing on the wall.\n"
        )
        assert bottles.verse(1) == expected

    def test_verse_zero(self, bottles):
        expected = (
            "No more bottles of thing on the wall, no more bottles of thing.\n"
            "Go to the store and buy some more, 99 bottles of thing on the wall.\n"
        )
        assert bottles.verse(0) == expected


class TestVerses:
    def test_verses_top_two(self, bottles):
        result = bottles.verses(99, 98)
        assert result == (
            "99 bottles of thing on the wall, 99 bottles of thing.\n"
            "Take one down and pass it around, 98 bottles of thing on the wall.\n"
            "\n"
            "98 bottles of thing on the wall, 98 bottles of thing.\n"
            "Take one down and pass it around, 97 bottles of thing on the wall.\n"
        )

    def test_verses_bottom_three(self, bottles):
        result = bottles.verses(2, 0)
        assert result == (
            "2 bottles of thing on the wall, 2 bottles of thing.\n"
            "Take one down and pass it around, 1 bottle of thing on the wall.\n"
            "\n"
            "1 bottle of thing on the wall, 1 bottle of thing.\n"
            "Take it down and pass it around, no more bottles of thing on the wall.\n"
            "\n"
            "No more bottles of thing on the wall, no more bottles of thing.\n"
            "Go to the store and buy some more, 99 bottles of thing on the wall.\n"
        )


class TestSong:
    def test_song_starts_correctly(self, bottles):
        lines = bottles.song().splitlines()
        assert lines[0] == "99 bottles of thing on the wall, 99 bottles of thing."

    def test_song_ends_correctly(self, bottles):
        lines = bottles.song().splitlines()
        assert lines[-1] == "Go to the store and buy some more, 99 bottles of thing on the wall."

    def test_song_verse_count(self, bottles):
        # 100 verses (99 down to 0), each separated by a blank line → 100 verse blocks
        verse_blocks = bottles.song().split("\n\n")
        assert len(verse_blocks) == 100

    def test_song_includes_singular_bottle(self, bottles):
        assert "1 bottle of thing on the wall" in bottles.song()
