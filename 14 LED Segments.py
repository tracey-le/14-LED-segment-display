# Implementation of 14 Segment Display in Python
# Input from the user

ch = input("Enter any Word: ")
#Convert the input string to uppercase
Ch_upper=ch.upper()
Ch_len=len(Ch_upper)

# Function to create a dictionary of segments for each letter

def my_variable():
    segments = {
        "top": False,
        "lt": False,
        "dlt": False,
        "ct": False,
        "drt": False,
        "rt": False,
        "cl": False,
        "cr": False,
        "ld": False,
        "dld": False, 
        "cd": False,
        "drd": False,
        "rd": False,
        "down": False
    }
    return segments


# Function to turn on the correct segments for each letter


def my_letter(segments,letter):
    if letter == "A":
        segments["top"] = True
        segments["rt"] = True
        segments["rd"] = True
        segments["lt"] = True
        segments["ld"] = True
        segments["cl"] = True
        segments["cr"] = True
    
    elif letter == "B":
        segments["top"] = True
        segments["down"] = True
        segments["rt"] = True
        segments["rd"] = True
        segments["ct"] = True
        segments["cd"] = True
        segments["cr"] = True
    
    elif letter == "C":
        segments["top"] = True
        segments["lt"] = True
        segments["ld"] = True
        segments["down"] = True
        
    elif letter == "D":
        segments["top"] = True
        segments["down"] = True
        segments["rt"] = True
        segments["rd"] = True
        segments["ct"] = True
        segments["cd"] = True
        
    elif letter == "E":
        segments["top"] = True
        segments["lt"] = True
        segments["ld"] = True
        segments["down"] = True
        segments["cl"] = True
        segments["cr"] = True
        
    elif letter == "F":
        segments["top"] = True
        segments["lt"] = True
        segments["ld"] = True
        segments["cl"] = True
        segments["cr"] = True
        
    elif letter == "G":
        segments["top"] = True
        segments["down"] = True
        segments["lt"] = True
        segments["ld"] = True
        segments["rd"] = True
        segments["cr"] = True
        
    elif letter == "H":
        segments["lt"] = True
        segments["ld"] = True
        segments["rt"] = True
        segments["rd"] = True
        segments["cr"] = True
        segments["cl"] = True
        
    elif letter == "I":
        segments["top"] = True
        segments["down"] = True
        segments["ct"] = True
        segments["cd"] = True

    elif letter == "J":
        segments["down"] = True
        segments["rt"] = True
        segments["rd"] = True
        segments["ld"] = True
        
    elif letter == "K":
        segments["lt"] = True
        segments["ld"] = True
        segments["cl"] = True
        segments["drt"] = True
        segments["drd"] = True
        
    elif letter == "L":
        segments["lt"] = True
        segments["ld"] = True
        segments["down"] = True

    elif letter == "M":
        segments["lt"] = True
        segments["ld"] = True
        segments["rt"] = True
        segments["rd"] = True
        segments["drt"] = True
        segments["dlt"] = True
        
    elif letter == "N":
        segments["lt"] = True
        segments["ld"] = True
        segments["rt"] = True
        segments["rd"] = True
        segments["dlt"] = True
        segments["drd"] = True
        
    elif letter == "O":
        segments["lt"] = True
        segments["ld"] = True
        segments["rt"] = True
        segments["rd"] = True
        segments["top"] = True
        segments["down"] = True

    elif letter == "P":
        segments["lt"] = True
        segments["rt"] = True
        segments["ld"] = True
        segments["cl"] = True
        segments["cr"] = True
        segments["top"] = True        

    elif letter == "Q":
        segments["lt"] = True
        segments["ld"] = True
        segments["rt"] = True
        segments["drd"] = True
        segments["rd"] = True
        segments["top"] = True
        segments["down"] = True
        
    elif letter == "R":
        segments["lt"] = True
        segments["ld"] = True
        segments["rt"] = True
        segments["top"] = True
        segments["drd"] = True
        segments["cr"] = True
        
    elif letter == "S":
        segments["top"] = True
        segments["down"] = True
        segments["cr"] = True
        segments["cl"] = True
        segments["lt"] = True
        segments["rd"] = True
        
    elif letter == "T":
        segments["top"] = True
        segments["cd"] = True
        segments["ct"] = True
        
    elif letter == "U":
        segments["lt"] = True
        segments["ld"] = True
        segments["rt"] = True
        segments["rd"] = True
        segments["down"] = True
        
    elif letter == "V":
        segments["lt"] = True
        segments["ld"] = True
        segments["drt"] = True
        segments["dld"] = True
        
    elif letter == "W":
        segments["lt"] = True
        segments["ld"] = True
        segments["rd"] = True
        segments["rt"] = True
        segments["drd"] = True
        segments["dld"] = True
        
    elif letter == "X":
        segments["dlt"] = True
        segments["dld"] = True
        segments["drt"] = True
        segments["drd"] = True
        
    elif letter == "Y":
        segments["cd"] = True
        segments["dlt"] = True
        segments["drt"] = True

    elif letter == "Z":
        segments["top"] = True
        segments["down"] = True
        segments["drt"] = True
        segments["dld"] = True
        
    return ch

# Function to print the segments for each letter


def mys(all_word_segement):
    
    for segments in all_word_segement:
    # Layer 1: Top
        if segments["top"] == True:
            print(" --- ",end="")
        else:
            print("     ",end="")
        
    print("")
    
        
    # Layer 2: Upper walls and diagonals
    for segments in all_word_segement:
        if segments["lt"] == True:
            print("|", end="")
        else:
            print(" ", end="")
        
        if segments["dlt"] == True:
            print("\\", end="")
        else:
            print(" ", end="")
        
        if segments["ct"] == True:
            print("|", end="")
        else:
            print(" ", end="")
        
        if segments["drt"] == True:
            print("/", end="")
        else:
            print(" ", end="")    
        
        if segments["rt"] == True:
            print("|",end="")
        else:
            print(" ",end="")
        
    
    print("")
    # Layer 3: Middle crossbar
    for segments  in all_word_segement:
        if segments["cl"] == True:
            print(" -", end="")
        else:
            print("  ", end="")
        
        if segments["cr"] == True:
            print("-- ",end="")
        else:
            print("   ",end="")
        
        
    print("")
    # Layer 4: Lower walls and diagonals
    for segments in all_word_segement:
        if segments["ld"] == True:
            print("|", end="")
        else:
            print(" ", end="")
        
        if segments["dld"] == True:
            print("/", end="")
        else:
            print(" ", end="")
        
        if segments["cd"] == True:
            print("|", end="")
        else:
            print(" ", end="")
        
        if segments["drd"] == True:
            print("\\", end="")
        else:
            print(" ", end="")
        
        if segments["rd"] == True:
            print("|",end="")
        else:
            print(" ",end="")
        
        
    print("")    
    # Layer 5: Down
    for segments in all_word_segement:
        if segments["down"] == True:
            print(" --- ",end="")
        else:
            print("     ",end="")

# To add the segments for each letter in the input word and print them horizontally

all_word_segement=[]

ch=""
for i in range(Ch_len):
    ch_=Ch_upper[i]
    
# Call the function to create a dictionary of segments for each letter
    SEGMENTS = my_variable()

# Turn on the correct segments for the chosen letter
    my_letter(SEGMENTS,ch_)

# Store the True segments to print it horizontally
    all_word_segement.append(SEGMENTS)

#Print the letter to the terminal
mys(all_word_segement)
