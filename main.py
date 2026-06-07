import string

TEXTS = [
    '''Situated about 10 miles west of Kemmerer,
    Fossil Butte is a ruggedly impressive
    topographic feature that rises sharply
    some 1000 feet above Twin Creek Valley
    to an elevation of more than 7500 feet
    above sea level. The butte is located just
    north of US 30 and the Union Pacific Railroad,
    which traverse the valley.''',
    '''At the base of Fossil Butte are the bright
    red, purple, yellow and gray beds of the Wasatch
    Formation. Eroded portions of these horizontal
    beds slope gradually upward from the valley floor
    and steepen abruptly. Overlying them and extending
    to the top of the butte are the much steeper
    buff-to-white beds of the Green River Formation,
    which are about 300 feet thick.''',
    '''The monument contains 8198 acres and protects
    a portion of the largest deposit of freshwater fish
    fossils in the world. The richest fossil fish deposits
    are found in multiple limestone layers, which lie some
    100 feet below the top of the butte. The fossils
    represent several varieties of perch, as well as
    other freshwater genera and herring similar to those
    in modern oceans. Other fish such as paddlefish,
    garpike and stingray are also present.'''
]

users = {
    "bob": "123",
    "ann": "pass123",
    "mike": "password123",
    "liz": "pass123"
}

line = "-" * 40

if __name__ == "__main__":

    user = input("username: ")
    password = input("password: ")

    if user in users and users[user] == password:
        print(line)
        print(f"Welcome to the app, {user}!")
        print(f"We have {len(TEXTS)} texts to be analyzed.")
        print(line)
    else:
        print(line)
        print("unregistered user, terminating the program..")
        print(line)
        exit()

    input_number = input(f"Enter a number btw. 1 and {len(TEXTS)} to select: ")

    if not input_number.isdigit():
        print("Invalid input, terminating the program.")
        exit()
    elif not (1 <= int(input_number) <= len(TEXTS)):
        print("Invalid selection, terminating the program.")
        exit()


    index = int(input_number) - 1
    selected = TEXTS[index]
    number_of_words = len(selected.split())

    print(f"There are {number_of_words} words in the selected text.")

    title, upper, lower, digit, digit_sum = 0, 0, 0, 0, 0

    # Create a translation table to remove punctuation
    translator = str.maketrans('', '', string.punctuation)
    # Remove punctuation and split into words
    clean_text = selected.translate(translator).split()

    for word in clean_text:
        if word.istitle():
            title += 1
        elif word.isupper():
            upper += 1
        elif word.islower():
            lower += 1
        elif word.isdigit():
            digit += 1
            digit_sum += int(word)

    print(line)
    print(f"There are {title} titlecase words.")
    print(f"There are {upper} uppercase words.")
    print(f"There are {lower} lowercase words.")
    print(f"There are {digit} numeric strings.")
    print(f"The sum of all the numbers {digit_sum}")
    print(line)

    # Find the length of the longest word
    longest = max(len(w) for w in clean_text)
    numbers = []

    for length in range(1, longest + 1):
        count = sum(1 for w in clean_text if len(w) == length)
        numbers.append(count)

    # Find the maximum count of words for any length to
    # determine the width of the bar graph
    max_count = max(numbers)
    # Determine the width of the bar graph based on
    # the maximum count or the header length
    width = max(max_count, len("OCCURRENCES"))

    print(f"{'LEN':>3} | {'OCCURRENCES':<{width}} | NR.")
    # Print the bar graph for each word length
    for length, count in enumerate(numbers, start=1):
        bar_graph = "*" * count
        print(f"{length:>3} | {bar_graph:<{width}} | {count}")