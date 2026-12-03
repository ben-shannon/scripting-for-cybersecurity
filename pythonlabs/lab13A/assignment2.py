num = int(input("Enter a number between 20 and 50: "))

print(f"Number: {num}")
print(f"Bitwise AND with 30: {num & 30}")
print(f"Bitwise OR with 30: {num | 30}")
print(f"Bitwise XOR with 30: {num ^ 30}")
print(f"Bitwise NOT: {~num}")
print(f"Right shift by 5: {num >> 5}")
print(f"Left shift by 3: {num << 3}")