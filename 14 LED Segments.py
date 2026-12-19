# Implementation of 14 Segment Display in Python
from collections import defaultdict

SEGMENT_LENGTH = 0.1
START_X = -0.9
START_Y = 0.1
LETTER_SPACING = 0.08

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

def render_segments(all_word_segement):
    for segments in all_word_segement:
        # Layer 1: Top
        if segments["top"] == True:
            print(" --- ", end="")
        else:
            print("     ", end="")

    print("")

    # Layer 2: Upper walls and diagonals
    for segments in all_word_segement:
        if segments["left_upper"] == True:
            print("|", end="")
        else:
            print(" ", end="")

        if segments["diagonal_left_upper"] == True:
            print("\\", end="")
        else:
            print(" ", end="")

        if segments["center_upper"] == True:
            print("|", end="")
        else:
            print(" ", end="")

        if segments["diagonal_right_upper"] == True:
            print("/", end="")
        else:
            print(" ", end="")

        if segments["right_upper"] == True:
            print("|", end="")
        else:
            print(" ", end="")

    print("")
    # Layer 3: Middle crossbar
    for segments in all_word_segement:
        if segments["center_left"] == True:
            print(" -", end="")
        else:
            print("  ", end="")

        if segments["center_right"] == True:
            print("-- ", end="")
        else:
            print("   ", end="")

    print("")
    # Layer 4: Lower walls and diagonals
    for segments in all_word_segement:
        if segments["left_lower"] == True:
            print("|", end="")
        else:
            print(" ", end="")

        if segments["diagonal_left_lower"] == True:
            print("/", end="")
        else:
            print(" ", end="")

        if segments["center_lower"] == True:
            print("|", end="")
        else:
            print(" ", end="")

        if segments["diagonal_right_lower"] == True:
            print("\\", end="")
        else:
            print(" ", end="")

        if segments["right_lower"] == True:
            print("|", end="")
        else:
            print(" ", end="")

    print("")
    # Layer 5: Down
    for segments in all_word_segement:
        if segments["bottom"] == True:
            print(" --- ", end="")
        else:
            print("     ", end="")


# Input from the user

input_string = input("Enter any Word: ")
# input_string = "hello world"
# Convert the input string to uppercase
input_string_uppercase = input_string.upper()

# Function to create a dictionary of segments for each letter

# To add the segments for each letter in the input word and print them horizontally

input_string_segments = []

point_x = START_X
point_y = START_Y

input_string = ""
for character in input_string_uppercase:

    # Call the function to create a dictionary of segments for each letter

    # Turn on the correct segments for the chosen letter
    letter_segments = create_segments_for_letter(character)

    # Store the True segments to print it horizontally
    input_string_segments.append(letter_segments)

# Print the letter to the terminal
render_segments(input_string_segments)
