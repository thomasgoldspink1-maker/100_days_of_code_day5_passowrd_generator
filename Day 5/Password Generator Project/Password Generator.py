letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

print("Welcome to the PyPassword Generator!")
nr_letters = int(input("How many letters would you like in your password?\n"))
nr_symbols = int(input(f"How many symbols would you like?\n"))
nr_numbers = int(input(f"How many numbers would you like?\n"))

import random

part_1 = ""
for letter in range(nr_letters):
    part_1 += (random.choice(letters))

part_2 = ""
for symbol in range(nr_symbols):
    part_2 += (random.choice(symbols))

part_3 = ""
for number in range(nr_numbers):
    part_3 += (random.choice(numbers))

password_bits = [part_1, part_2, part_3]
password = "".join(password_bits)


indi_char = list(password)
random.shuffle(indi_char)
result = "".join(indi_char)
# # print(type(mixed))
# print(mixed)
# print(indi_char)
print(result)

# comments on this task! WOW found it really hard to figure out the random.shuffle mechanic, this took so long.
# basically there are different types of function, some that return something e.g. print or len or random.choice.
# and others that just modify and existing variable e.g. shuffle or sort.
# if its returns something, ir needs a new name to be used e.g. x = randome.choice, but if it modifies then no new name needed!
# so here we DONT need to name the output of the random shuffle, indi_char is just shuffled forever, but we  DO need to name the .join output
# if we do x = random.shuffle(y) and ask print(x) we just get - none as it doesnt see any issue, the shuffle is simply done, nothing to return.
# Also if you ever need to shuffle something it shuffles the list, you might need to combine a list (.join) then break it up again (list) to shuffle the individual characters.