file = open("sample.txt", "r")

search_text = input("Enter text to search: ")

content = file.read()

if search_text in content:
    print("Text found in the file")
else:
    print("Text not found in the file")

file.close()
