import random

# letters, numbers and symbol options:
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

#User interaction interface:
print("Welcome to the PyPassword Generator!")
nr_letters = int(input("How many letters would you like in your password?\n"))
nr_symbols = int(input(f"How many symbols would you like?\n"))
nr_numbers = int(input(f"How many numbers would you like?\n"))

# Variables and lists for the functionality of the program.
combined_character_list = []
final_password_string: str = ""
letters_list = []
symbols_list = []
numbers_list = []

# This conditional appends a random letter to and empty list called
# letters_list the number of times the user indicates
# Each time it is a random choice for the list.
if nr_letters > 0:
    for each_letter in range(1, nr_letters + 1):
        letters_list.append(random.choice(letters))

# This conditional if true appends a random symbol to and empty list called
# symbols_list from a range indicated by the user.
if nr_symbols > 0:
    for each_symbol in range (1, nr_symbols + 1):
        symbols_list.append(random.choice(symbols))

#This conditional if true appends a random number from the nr_numbers list
# to an empty list called numbers_list from a range indicated by the user.
if nr_numbers > 0:
    for each_number in range(1, nr_numbers + 1):
        numbers_list.append(random.choice(numbers))

# Adds all the characters in the respective letters, symbols, numbers list
# to a combined list using extend() function.
combined_character_list.extend(letters_list)
combined_character_list.extend(symbols_list)
combined_character_list.extend(numbers_list)

#This for loop is in charge of creating the final password string: (Formated)
for all_contents in combined_character_list:
    final_password_string += str(all_contents)
print(f"Your formated random generated password is: {final_password_string}")

# shuffles the contents of the list randomly each time.
random.shuffle(combined_character_list)

# Cleans the contents of the string.
final_password_string = ""

# This for loop is in charge of creating the final 'shuffled' password string.
for all_contents in combined_character_list:
    final_password_string += str(all_contents)


print(f"Your fully random generated password is: {final_password_string} ")

