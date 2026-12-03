a = 20
b = 30
c = 40
d = 50

num = int(input("Enter a number between 20 and 50: "))

# First check: is it within the overall range a to d?
if a <= num <= d:
    print(f"{num} falls in the range of {a} and {d}.")

    # Then find the sub-range
    if a <= num <= b:
        print(f"{num} is between a and b ({a}-{b}).")
    elif b < num <= c:
        print(f"{num} is between b and c ({b}-{c}).")
    else:
        print(f"{num} is between c and d ({c}-{d}).")
else:
    print(f"{num} is outside the range of {a} and {d}.")