a = [2023, "setu", "Carlow"]
b = ["kilkenny road", "Co Carlow"]

# 1. extend(): add the elements of b to a
a.extend(b)
print(a)
# [2023, 'setu', 'Carlow', 'kilkenny road', 'Co Carlow']

# 2. insert(): put "R93 V960" in the 2nd position (index 1)
a.insert(1, "R93 V960")
print(a)
# [2023, 'R93 V960', 'setu', 'Carlow', 'kilkenny road', 'Co Carlow']

# 3. pop(): remove the last item and print it
removed = a.pop()
print(removed)
# Co Carlow
print(a)
# [2023, 'R93 V960', 'setu', 'Carlow', 'kilkenny road']

# 4. index(): get the index of "setu"
print(a.index("setu"))
# 2

# 5. count(): how many times "setu" appears in a
print(a.count("setu"))
# 1

# 6. copy(): create a copy (c) of a
c = a.copy()
print(c)
# [2023, 'R93 V960', 'setu', 'Carlow', 'kilkenny road']