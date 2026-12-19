# Implementation of 14 Segment Display in Python
# based on https://github.com/haroonahmadg/14-LED-segment-display
from collections import defaultdict
import json

# Function to turn on the correct segments for each letter
def create_segments_for_letter(letter):
    segments = defaultdict(bool)
    if letter == "A":
        segments["top"] = True
        segments["right_upper"] = True
        segments["right_lower"] = True
        segments["left_upper"] = True
        segments["left_lower"] = True
        segments["center_left"] = True
        segments["center_right"] = True

    elif letter == "B":
        segments["top"] = True
        segments["bottom"] = True
        segments["right_upper"] = True
        segments["right_lower"] = True
        segments["center_upper"] = True
        segments["center_lower"] = True
        segments["center_right"] = True

    elif letter == "C":
        segments["top"] = True
        segments["left_upper"] = True
        segments["left_lower"] = True
        segments["bottom"] = True

    elif letter == "D":
        segments["top"] = True
        segments["bottom"] = True
        segments["right_upper"] = True
        segments["right_lower"] = True
        segments["center_upper"] = True
        segments["center_lower"] = True

    elif letter == "E":
        segments["top"] = True
        segments["left_upper"] = True
        segments["left_lower"] = True
        segments["bottom"] = True
        segments["center_left"] = True
        segments["center_right"] = True

    elif letter == "F":
        segments["top"] = True
        segments["left_upper"] = True
        segments["left_lower"] = True
        segments["center_left"] = True
        segments["center_right"] = True

    elif letter == "G":
        segments["top"] = True
        segments["bottom"] = True
        segments["left_upper"] = True
        segments["left_lower"] = True
        segments["right_lower"] = True
        segments["center_right"] = True

    elif letter == "H":
        segments["left_upper"] = True
        segments["left_lower"] = True
        segments["right_upper"] = True
        segments["right_lower"] = True
        segments["center_right"] = True
        segments["center_left"] = True

    elif letter == "I":
        segments["top"] = True
        segments["bottom"] = True
        segments["center_upper"] = True
        segments["center_lower"] = True

    elif letter == "J":
        segments["bottom"] = True
        segments["right_upper"] = True
        segments["right_lower"] = True
        segments["left_lower"] = True

    elif letter == "K":
        segments["left_upper"] = True
        segments["left_lower"] = True
        segments["center_left"] = True
        segments["diagonal_right_upper"] = True
        segments["diagonal_right_lower"] = True

    elif letter == "L":
        segments["left_upper"] = True
        segments["left_lower"] = True
        segments["bottom"] = True

    elif letter == "M":
        segments["left_upper"] = True
        segments["left_lower"] = True
        segments["right_upper"] = True
        segments["right_lower"] = True
        segments["diagonal_right_upper"] = True
        segments["diagonal_left_upper"] = True

    elif letter == "N":
        segments["left_upper"] = True
        segments["left_lower"] = True
        segments["right_upper"] = True
        segments["right_lower"] = True
        segments["diagonal_left_upper"] = True
        segments["diagonal_right_lower"] = True

    elif letter == "O":
        segments["left_upper"] = True
        segments["left_lower"] = True
        segments["right_upper"] = True
        segments["right_lower"] = True
        segments["top"] = True
        segments["bottom"] = True

    elif letter == "P":
        segments["left_upper"] = True
        segments["right_upper"] = True
        segments["left_lower"] = True
        segments["center_left"] = True
        segments["center_right"] = True
        segments["top"] = True

    elif letter == "Q":
        segments["left_upper"] = True
        segments["left_lower"] = True
        segments["right_upper"] = True
        segments["diagonal_right_lower"] = True
        segments["right_lower"] = True
        segments["top"] = True
        segments["bottom"] = True

    elif letter == "R":
        segments["left_upper"] = True
        segments["left_lower"] = True
        segments["right_upper"] = True
        segments["top"] = True
        segments["diagonal_right_lower"] = True
        segments["center_right"] = True

    elif letter == "S":
        segments["top"] = True
        segments["bottom"] = True
        segments["center_right"] = True
        segments["center_left"] = True
        segments["left_upper"] = True
        segments["right_lower"] = True

    elif letter == "T":
        segments["top"] = True
        segments["center_lower"] = True
        segments["center_upper"] = True

    elif letter == "U":
        segments["left_upper"] = True
        segments["left_lower"] = True
        segments["right_upper"] = True
        segments["right_lower"] = True
        segments["bottom"] = True

    elif letter == "V":
        segments["left_upper"] = True
        segments["left_lower"] = True
        segments["diagonal_right_upper"] = True
        segments["diagonal_left_lower"] = True

    elif letter == "W":
        segments["left_upper"] = True
        segments["left_lower"] = True
        segments["right_lower"] = True
        segments["right_upper"] = True
        segments["diagonal_right_lower"] = True
        segments["diagonal_left_lower"] = True

    elif letter == "X":
        segments["diagonal_left_upper"] = True
        segments["diagonal_left_lower"] = True
        segments["diagonal_right_upper"] = True
        segments["diagonal_right_lower"] = True

    elif letter == "Y":
        segments["center_lower"] = True
        segments["diagonal_left_upper"] = True
        segments["diagonal_right_upper"] = True

    elif letter == "Z":
        segments["top"] = True
        segments["bottom"] = True
        segments["diagonal_right_upper"] = True
        segments["diagonal_left_lower"] = True

    return segments


# Function to print the segments for each letter

def render_segments(input_string_segments, start_x, start_y, color, segment_length, letter_spacing):
    point_x = start_x
    point_y = start_y

    for segments in input_string_segments:
        # Layer 1: Top
        if segments["top"]:
            # Draw horizontal top line
            commands.append(set_color(*BLACK))
            commands.append(move(point_x, point_y))
            commands.append(set_color(*color))
            point_x += segment_length
            commands.append(move(point_x, point_y))
            commands.append(set_color(*BLACK))
        else:
            point_x += segment_length
            commands.append(move(point_x, point_y))

        # Add spacing between characters
        point_x += letter_spacing

    point_x = start_x
    # Layer 2: Upper walls and diagonals
    for segments in input_string_segments:
        if segments["left_upper"]:
            # Draw vertical upper left line
            commands.append(set_color(*BLACK))
            commands.append(move(point_x, point_y))
            commands.append(set_color(*color))
            commands.append(move(point_x, point_y - segment_length))
            commands.append(set_color(*BLACK))

        if segments["diagonal_left_upper"]:
            # Draw diagonal upper left line
            commands.append(set_color(*BLACK))
            commands.append(move(point_x, point_y))
            commands.append(set_color(*color))
            commands.append(move(point_x + segment_length * 0.5, point_y - segment_length))
            commands.append(set_color(*BLACK))

        if segments["center_upper"]:
            # Draw vertical center upper left line
            commands.append(set_color(*BLACK))
            commands.append(move(point_x + segment_length * 0.5, point_y))
            commands.append(set_color(*color))
            commands.append(move(point_x + segment_length * 0.5, point_y - segment_length))
            commands.append(set_color(*BLACK))

        if segments["diagonal_right_upper"]:
            # Draw diagonal upper right line
            commands.append(set_color(*BLACK))
            commands.append(move(point_x + segment_length, point_y))
            commands.append(set_color(*color))
            commands.append(move(point_x + segment_length * 0.5, point_y - segment_length))
            commands.append(set_color(*BLACK))

        if segments["right_upper"]:
            # Draw vertical upper right line
            commands.append(set_color(*BLACK))
            commands.append(move(point_x + segment_length, point_y))
            commands.append(set_color(*color))
            commands.append(move(point_x + segment_length, point_y - segment_length))
            commands.append(set_color(*BLACK))

        point_x += segment_length
        point_x += letter_spacing

    point_x = start_x
    point_y -= segment_length
    # Layer 3: Middle crossbar
    for segments in input_string_segments:
        if segments["center_left"]:
            # Draw horizontal center left line
            commands.append(set_color(*BLACK))
            commands.append(move(point_x, point_y))
            commands.append(set_color(*color))
            commands.append(move(point_x + segment_length * 0.5, point_y))
            commands.append(set_color(*BLACK))

        if segments["center_right"]:
            # Draw horizontal center right line
            commands.append(set_color(*BLACK))
            commands.append(move(point_x + segment_length * 0.5, point_y))
            commands.append(set_color(*color))
            commands.append(move(point_x + segment_length, point_y))
            commands.append(set_color(*BLACK))

        point_x += segment_length
        point_x += letter_spacing

    point_x = start_x
    # Layer 4: Lower walls and diagonals
    for segments in input_string_segments:
        if segments["left_lower"]:
            # Draw vertical lower left line
            commands.append(set_color(*BLACK))
            commands.append(move(point_x, point_y))
            commands.append(set_color(*color))
            commands.append(move(point_x, point_y - segment_length))
            commands.append(set_color(*BLACK))

        if segments["diagonal_left_lower"]:
            # Draw diagonal lower left line
            commands.append(set_color(*BLACK))
            commands.append(move(point_x + segment_length * 0.5, point_y))
            commands.append(set_color(*color))
            commands.append(move(point_x, point_y - segment_length))
            commands.append(set_color(*BLACK))

        if segments["center_lower"]:
            # Draw vertical lower center line
            commands.append(set_color(*BLACK))
            commands.append(move(point_x + segment_length * 0.5, point_y))
            commands.append(set_color(*color))
            commands.append(move(point_x + segment_length * 0.5, point_y - segment_length))
            commands.append(set_color(*BLACK))

        if segments["diagonal_right_lower"] == True:
            # Draw diagonal lower right line
            commands.append(set_color(*BLACK))
            commands.append(move(point_x + segment_length * 0.5, point_y))
            commands.append(set_color(*color))
            commands.append(move(point_x + segment_length, point_y - segment_length))
            commands.append(set_color(*BLACK))

        if segments["right_lower"] == True:
            # Draw vertical lower right line
            commands.append(set_color(*BLACK))
            commands.append(move(point_x + segment_length, point_y))
            commands.append(set_color(*color))
            commands.append(move(point_x + segment_length, point_y - segment_length))
            commands.append(set_color(*BLACK))

        point_x += segment_length
        point_x += letter_spacing

    point_x = start_x
    point_y -= segment_length
    # Layer 5: Down
    for segments in input_string_segments:
        if segments["bottom"]:
            # Draw horizontal bottom line
            commands.append(set_color(*BLACK))
            commands.append(move(point_x, point_y))
            commands.append(set_color(*color))
            commands.append(move(point_x + segment_length, point_y))
            commands.append(set_color(*BLACK))
        point_x += segment_length
        point_x += letter_spacing

# Function to create a dictionary of segments for each letter

# To add the segments for each letter in the input word and print them horizontally

SEGMENT_LENGTH = 0.1
START_X = -0.7
START_Y = 0.75
LETTER_SPACING = 0.08

COLORS = [
    (160, 0, 5),  # magenta
    (160, 1, 0),  # orange
    (90, 10, 0),  # yellow
    (0, 20, 0),  # green
    (0, 40, 40),  # cyan
]
BLACK = (0, 0, 0)


def move(x, y):
    return {"op": "move", "x": round(x, 4), "y": round(y, 4), "z": 0}


def set_color(r, g, b):
    return {"op": "set_color", "r": r, "g": g, "b": b}


# Input from the user

# input_string = input("Enter any Word: ")
input_strings = ["hello", "light", "plotter", "recurse", "center"]
# Convert the input string to uppercase
input_strings_uppercase = []
for input_string in input_strings:
    input_string_uppercase = input_string.upper()
    input_strings_uppercase.append(input_string_uppercase)

input_strings_segments = []

for input_string_uppercase in input_strings_uppercase:
    input_string_segments = []
    for character in input_string_uppercase:
        # Turn on the correct segments for the chosen letter
        letter_segments = create_segments_for_letter(character)

        # Store the True segments to print it horizontally
        input_string_segments.append(letter_segments)
    input_strings_segments.append(input_string_segments)

commands = []

# Render segments as move/set_color commands, and add to list of commands
line_point_y = START_Y
color_index = 0
for input_string_segments in input_strings_segments:
    render_segments(input_string_segments, START_X, line_point_y, COLORS[color_index], SEGMENT_LENGTH, LETTER_SPACING)
    line_point_y -= (LETTER_SPACING + 2 * SEGMENT_LENGTH)
    color_index += 1

print(f"Number of commands: {len(commands)}")

with open("14-segment-light-plotter.json", "w") as f:
    json.dump({"name": "hello light plotter rc 14-segment text", "commands": commands}, f, indent=2)
