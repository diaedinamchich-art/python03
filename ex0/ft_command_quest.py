import sys

print("=== Command Quest ===")
if len(sys.argv) == 1:
    print("No arguments provided!")
print("Program name:", sys.argv[0])
if len(sys.argv) > 1:
    print("Argument received:", len(sys.argv) - 1)
    i = 1
    while i < len(sys.argv):
        print(f"Argument {i}: {sys.argv[i]}")
        i += 1
print("Total arguments:", len(sys.argv))
