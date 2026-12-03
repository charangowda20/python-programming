# Open the file in read mode
with open("sample.txt", "r") as file:

    # Read all lines
    lines = file.readlines()

    # Count the lines
    count = len(lines)

print("Total number of lines:", count)
