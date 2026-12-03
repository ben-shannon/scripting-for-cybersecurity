n = int(input("Enter number of elements of the list to be created : "))

a = []
for i in range(n):
    a.append(int(input()))

new_list = [a[0], a[-1]]
print(new_list)