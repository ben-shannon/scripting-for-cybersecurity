charset = ['f', 'a', 'b', 'c', 'j', 'i', 'e', '*', ')', '£', '2', '/', 's', 'o']

# Using a for loop
found = False
for ch in charset:
    if ch == 'e':
        found = True
        break

if found:
    print("for loop: 'e' is in the list.")
else:
    print("for loop: 'e' is not in the list.")

# Using a while loop
found = False
i = 0
while i < len(charset):
    if charset[i] == 'e':
        found = True
        break
    i += 1

if found:
    print("while loop: 'e' is in the list.")
else:
    print("while loop: 'e' is not in the list.")