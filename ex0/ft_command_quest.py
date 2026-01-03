import sys

string = sys.argv
print("=== Command Quest ===")
ac = len(sys.argv)
if ac < 2:
    print("No arguments provided!")
    print(f"Program name: {string[0]}")
    print(f"Total arguments: {ac}")
else:
    print(f"Program name: {string[0]}")
    print(f"Arguments received: {ac - 1}")
    for i in range(1, ac):
        print(f"Argument {i}: {string[i]}")
    print(f"Total arguments: {ac}")
