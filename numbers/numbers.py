MAX_VALUE = 25
MIN_VALUE = 11

a = 5
b = 6

print(f"a + b = {a + b}\n")
print(f"a - b = {a - b}\n")
print(f"a * b = {a * b}\n")
print(f"a / b = {a / b}\n")
print(f"a % b = {a % b}\n")
print(f"a ** b = {a ** b}\n")

print("Say Hello")

for i in range(10):
    for j in range(20):
        # print("*", end="")
        if (i < j):
            print("", end="")
        else:
            print("*", end="")
    print("\n", end="")