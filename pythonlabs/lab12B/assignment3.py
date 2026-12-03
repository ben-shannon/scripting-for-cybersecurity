text = "The quick brown dog jumps over the lazy cat"

words = text.split()
print(words)

long_words = []
for word in words:
    if len(word) > 3:
        long_words.append(word)

print(long_words)
