def bottles(n)
  case n
  when 0 then "no more bottles"
  when 1 then "1 bottle"
  else        "#{n} bottles"
  end
end

99.downto(1) do |i|
  puts "#{bottles(i).capitalize} of beer on the wall, #{bottles(i)} of beer."
  if i > 1
    puts "Take one down and pass it around, #{bottles(i - 1)} of beer on the wall."
  else
    puts "Take it down and pass it around, no more bottles of beer on the wall."
  end
  puts
end

puts "No more bottles of beer on the wall, no more bottles of beer."
puts "Go to the store and buy some more, 99 bottles of beer on the wall."
