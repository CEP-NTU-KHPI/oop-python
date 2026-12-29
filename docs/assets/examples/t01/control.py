x = 10
y = 20
if x == y:
    print("==")
elif x <= y:
    print("<=")
else:
    print(">")
print("<" if x < y else ">=")

while y:
    print(y, end="")
    y -= 1
print()

total = 0
for val in range(-10, 10):
    total += val
print(f"Sum = {total}")
