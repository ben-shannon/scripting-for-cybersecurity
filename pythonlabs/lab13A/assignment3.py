def create_list():
    """Create a list of single-character strings from user input."""
    text = input("Enter characters separated by spaces (e.g. a b c d e): ")
    return text.split()


def replace_vowels(original):
    """Return a copy of the list with each vowel replaced by an incrementing integer."""
    vowels = "aeiouAEIOU"
    counter = 1  # initial value of the integer
    new_list = []

    for item in original:
        if item in vowels:
            new_list.append(counter)
            counter += 1
        else:
            new_list.append(item)

    return new_list


# Main program
list1 = create_list()
list2 = replace_vowels(list1)

print("list1:", list1)
print("list2:", list2)