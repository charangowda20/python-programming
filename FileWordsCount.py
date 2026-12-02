# Open the file in read mode
with open("sample.txt", "r") as file:

    # Read the file content
    content = file.read()

    # Split the content into words
    words = content.split()

    # Count the words
    count = len(words)

print("Total number of words:", count)
