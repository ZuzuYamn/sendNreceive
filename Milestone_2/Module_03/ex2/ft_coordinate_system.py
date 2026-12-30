#!/usr/bin/env python3
import math


def get_player_pos() -> tuple[float, float, float]:
    while 1:
        raw_inp = input("Enter new coordinates as floats in format 'x,y,z': ")
        data = raw_inp.split(',')
        if len(data) != 3:
            print("Invalid syntax")
            continue
        cords = []
        valid = True
        for part in data:
            clean = part.strip()
            try:
                cords.append(float(clean))
            except ValueError as error:
                print(f"Error on parameter '{clean}': {error}")
                valid = False
                break
        if valid:
            return (cords[0], cords[1], cords[2])


def calculate_distance() -> None:
    print("=== Game Coordinate System ===")

    print("Get a first set of coordinates")
    p1: tuple[float, float, float] = get_player_pos()
    print(f"Got a first tuple: {p1}")
    print(f"It includes: X={p1[0]}, Y={p1[1]}, Z={p1[2]}")
    print(f"Distance to center: "
          f"{math.sqrt((p1[0])**2 +(p1[1])**2 + (p1[2])**2):.4f}\n")

    print("Get a second set of coordinates")
    p2: tuple[float, float, float] = get_player_pos()
    x = p2[0] - p1[0]
    y = p2[1] - p1[1]
    z = p2[2] - p1[2]
    print(f"Distance between the 2 sets of coordinates: "
          f"{math.sqrt(x**2 + y**2 + z**2):.4f}")
