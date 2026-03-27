require "minitest/autorun"
require_relative "../lib/bottles"

class BottlesTest < Minitest::Test
  def test_verse_99
    expected =
      "99 bottles of thing on the wall, 99 bottles of thing.\n" \
      "Take one down and pass it around, 98 bottles of thing on the wall.\n"
    assert_equal expected, Bottles.new.verse(99)
  end

  def test_verse_98
    expected =
      "98 bottles of thing on the wall, 98 bottles of thing.\n" \
      "Take one down and pass it around, 97 bottles of thing on the wall.\n"
    assert_equal expected, Bottles.new.verse(98)
  end

  def test_verse_3
    expected =
      "3 bottles of thing on the wall, 3 bottles of thing.\n" \
      "Take one down and pass it around, 2 bottles of thing on the wall.\n"
    assert_equal expected, Bottles.new.verse(3)
  end

  def test_verse_2
    expected =
      "2 bottles of thing on the wall, 2 bottles of thing.\n" \
      "Take one down and pass it around, 1 bottle of thing on the wall.\n"
    assert_equal expected, Bottles.new.verse(2)
  end

  def test_verse_1
    expected =
      "1 bottle of thing on the wall, 1 bottle of thing.\n" \
      "Take it down and pass it around, no more bottles of thing on the wall.\n"
    assert_equal expected, Bottles.new.verse(1)
  end

  def test_verse_0
    expected =
      "No more bottles of thing on the wall, no more bottles of thing.\n" \
      "Go to the store and buy some more, 99 bottles of thing on the wall.\n"
    assert_equal expected, Bottles.new.verse(0)
  end

  def test_verses_range
    expected =
      "99 bottles of thing on the wall, 99 bottles of thing.\n" \
      "Take one down and pass it around, 98 bottles of thing on the wall.\n" \
      "\n" \
      "98 bottles of thing on the wall, 98 bottles of thing.\n" \
      "Take one down and pass it around, 97 bottles of thing on the wall.\n"
    assert_equal expected, Bottles.new.verses(99, 98)
  end

  def test_song_starts_with_99
    assert Bottles.new.song.start_with?(
      "99 bottles of thing on the wall"
    )
  end

  def test_song_ends_with_99
    assert Bottles.new.song.end_with?(
      "99 bottles of thing on the wall.\n"
    )
  end

  def test_song_contains_all_verses
    song = Bottles.new.song
    assert_includes song, "1 bottle of thing on the wall, 1 bottle of thing."
    assert_includes song, "No more bottles of thing on the wall"
  end
end
