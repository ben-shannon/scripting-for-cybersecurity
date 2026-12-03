import re

text = """Excavations in the 1990s demonstrated that the Rock was first settled ... lands"""  # paste the full text here

# remove citation markers like [3], then split on whitespace
clean = re.sub(r"\[\d+\]", "", text)
tokens = clean.split()

positions = {}
for i, tok in enumerate(tokens):
    word = tok.strip(".,;:!?()\"'’‘“”").lower()
    if word:
        positions.setdefault(word, []).append(i)

# convert lists to tuples
word_dict = {w: tuple(p) for w, p in positions.items()}

print(word_dict)

the_in = word_dict["the"] + word_dict["in"]
print("Average position of 'the' and 'in':", sum(the_in) / len(the_in))

longer_than_4 = {w for w in word_dict if len(w) > 4}
shorter_than_7 = {w for w in word_dict if len(w) < 7}

print(longer_than_4 & shorter_than_7)

def get_words():
    return list(word_dict.keys())

def get_numbers():
    return {1, 2, 3, 4, 5}

numbers = get_numbers()
numbers.update(get_words())
print(numbers)