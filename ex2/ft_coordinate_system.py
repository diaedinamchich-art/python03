import math

print("=== Game Coordinate System ===")
print()
position = (10, 20, 5)
print("Position created:", position)

p1 = (0, 0, 0)
p2 = position

distance = math.sqrt(
        (p2[0] - p1[0])**2 +
        (p2[1] - p1[1])**2 +
        (p2[2] - p2[2])**2 
)

print("Distance between", p1, "and", p2, ":", round(distance, 2))
print()

coord_str = "3, 4, 0"
print('Parsing coordinates:', f'"{coord_str}"')

try:
    parts = coord_str.split(",")
    parsed = (int(parts[0]), int(parts[1]), int(parts[2]))
    print("Parsed position", parsed)

    dist = math.sqrt(
            (parsed[0])**2 +
            (parsed[1])**2 +
            (parsed[2])**2
    )
    print("Distance between (0, 0, 0) and", parsed, ":", dist)
except Exception as e:
    print("Error parsing coordinates:", e)
print()

invalid = "abc,def,ghi"
print('Parsing invalid coordinates:', f'"{invalid}"')
try:
    parts = invalid.split(",")
    parsed = (int(parts[0]), int(parts[1]), int(parts[2]))
except Exception as e:
    print("Error parsing coordinates:", e)
    print("Error details - Type:", type(e).__name__, ", Args:", e.args)


print()
print("Unpacking demonstration:")

parsed = (3, 4, 0)
x, y, z = parsed

print(f"Player at x={x}, y={y}, z={z}")
print(f"Coordinates: X={x}, Y={y}, Z={z}")

