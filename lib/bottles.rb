class Bottles
  def song
    verses(99, 0)
  end

  def verses(from, to)
    from.downto(to).map { |i| verse(i) }.join("\n")
  end

  def verse(number)
    case number
    when 0
      "No more bottles of thing on the wall, " \
        "no more bottles of thing.\n" \
        "Go to the store and buy some more, " \
        "99 bottles of thing on the wall.\n"
    when 1
      "1 bottle of thing on the wall, " \
        "1 bottle of thing.\n" \
        "Take it down and pass it around, " \
        "no more bottles of thing on the wall.\n"
    when 2
      "2 bottles of thing on the wall, " \
        "2 bottles of thing.\n" \
        "Take one down and pass it around, " \
        "1 bottle of thing on the wall.\n"
    else
      "#{number} bottles of thing on the wall, " \
        "#{number} bottles of thing.\n" \
        "Take one down and pass it around, " \
        "#{number - 1} bottles of thing on the wall.\n"
    end
  end
end
