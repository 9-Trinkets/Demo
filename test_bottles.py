import pytest
from bottles import Bottles


@pytest.fixture
def song():
    return Bottles()


class TestVerse:
    def test_verse_99(self, song):
        expected = (
            "99 bottles of thing on the wall, 99 bottles of thing.\n"
            "Take one down and pass it around, "
            "98 bottles of thing on the wall.\n"
        )
        assert song.verse(99) == expected

    def test_verse_98(self, song):
        expected = (
            "98 bottles of thing on the wall, 98 bottles of thing.\n"
            "Take one down and pass it around, "
            "97 bottles of thing on the wall.\n"
        )
        assert song.verse(98) == expected

    def test_verse_3(self, song):
        expected = (
            "3 bottles of thing on the wall, 3 bottles of thing.\n"
            "Take one down and pass it around, "
            "2 bottles of thing on the wall.\n"
        )
        assert song.verse(3) == expected

    def test_verse_2(self, song):
        expected = (
            "2 bottles of thing on the wall, 2 bottles of thing.\n"
            "Take one down and pass it around, "
            "1 bottle of thing on the wall.\n"
        )
        assert song.verse(2) == expected

    def test_verse_1(self, song):
        expected = (
            "1 bottle of thing on the wall, 1 bottle of thing.\n"
            "Take it down and pass it around, "
            "no more bottles of thing on the wall.\n"
        )
        assert song.verse(1) == expected

    def test_verse_0(self, song):
        expected = (
            "No more bottles of thing on the wall, no more bottles of thing.\n"
            "Go to the store and buy some more, "
            "99 bottles of thing on the wall.\n"
        )
        assert song.verse(0) == expected


class TestVerses:
    def test_verses_99_to_98(self, song):
        expected = (
            "99 bottles of thing on the wall, 99 bottles of thing.\n"
            "Take one down and pass it around, "
            "98 bottles of thing on the wall.\n"
            "\n"
            "98 bottles of thing on the wall, 98 bottles of thing.\n"
            "Take one down and pass it around, "
            "97 bottles of thing on the wall.\n"
        )
        assert song.verses(99, 98) == expected

    def test_verses_2_to_0(self, song):
        expected = (
            "2 bottles of thing on the wall, 2 bottles of thing.\n"
            "Take one down and pass it around, "
            "1 bottle of thing on the wall.\n"
            "\n"
            "1 bottle of thing on the wall, 1 bottle of thing.\n"
            "Take it down and pass it around, "
            "no more bottles of thing on the wall.\n"
            "\n"
            "No more bottles of thing on the wall, no more bottles of thing.\n"
            "Go to the store and buy some more, "
            "99 bottles of thing on the wall.\n"
        )
        assert song.verses(2, 0) == expected

    def test_verses_single(self, song):
        assert song.verses(5, 5) == song.verse(5)


class TestLyrics:
    def test_lyrics_starts_with_99(self, song):
        assert song.lyrics().startswith("99 bottles of thing on the wall")

    def test_lyrics_ends_with_99(self, song):
        assert song.lyrics().endswith(
            "99 bottles of thing on the wall.\n"
        )

    def test_lyrics_contains_all_verses(self, song):
        lyrics = song.lyrics()
        # Spot check a few verses exist in the lyrics
        assert "1 bottle of thing on the wall" in lyrics
        assert "No more bottles of thing" in lyrics
        assert "50 bottles of thing on the wall" in lyrics

    def test_lyrics_verse_count(self, song):
        # 100 verses (99 down to 0), separated by blank lines
        verses = song.lyrics().split("\n\n")
        assert len(verses) == 100
