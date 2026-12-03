def same_elements(list1, list2):
    # Work on copies so the original lists are not changed
    a = list1.copy()
    b = list2.copy()

    # Loop through a copy of list1 so we can safely remove from a
    for item in list1:
        if item in a and item in b:
            a.remove(item)
            b.remove(item)

    # If both lists are empty, they had the same elements
    return len(a) == 0 and len(b) == 0


# Create the lists yourself and test them.
# Test lists used:
# list1 = [1,2,3,4,5], list2 = [5,4,3,2,1]   -> True
# list1 = [1,2,3,4,5], list2 = [5,4,3,2]     -> False (list2 is missing 1)
# list1 = [1,2,3], list2 = [1,2,3,4]         -> False (list2 has an extra element)
# list1 = [1,1,2], list2 = [1,2,2]           -> False (duplicates differ)
# list1 = [], list2 = []                     -> True

list1 = [1, 2, 3, 4, 5]
list2 = [5, 4, 3, 2, 1]

print(same_elements(list1, list2))