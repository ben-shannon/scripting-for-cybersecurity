import string

alphabet = frozenset(string.ascii_lowercase)
print(alphabet)

# a frozenset has no order, so sort it to get a-z back in sequence
letters = sorted(alphabet)

pairs = {(letters[i], letters[i + 1]): (ord(letters[i]), ord(letters[i + 1]))
         for i in range(len(letters) - 1)}
print(pairs)