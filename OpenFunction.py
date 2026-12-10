search_text = input("Enter text to search: ")

with open("sample.txt", "r") as file:
    content = file.read()

    if search_text in content:
        print("Text found in the file")
    else:
        print("Text not found in the file")
