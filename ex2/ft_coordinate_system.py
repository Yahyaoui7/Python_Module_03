import sys
import math

print("=== Game Coordinate System ===")

try:
    coord_str = sys.argv[1]
    print(f'Parsing coordinates: "{coord_str}"')

    parts = coord_str.split(",")
    if len(parts) != 3:
        raise ValueError("coordinates must be in format x,y,z")

    x, y, z = map(int, parts)

    position = (x, y, z)
    print(f"Position created: {position}")

    distance = math.sqrt(x**2 + y**2 + z**2)
    print(f"Distance between (0, 0, 0) and {position}: {distance:.2f}")

    a, b, c = position
    print("Unpacking demonstration:")
    print(f"Player at x={a}, y={b}, z={c}")
    print(f"Coordinates: X={a}, Y={b}, Z={c}")

except ValueError as e:
    (msg,) = e.args
    print(f"Error parsing coordinates: {msg}")
    print(f'Error details - Type: ValueError, Args: ("{msg}",)')

except IndexError:
    print("No coordinates provided.")
