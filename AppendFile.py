# Open the file in append mode
with open("sample.txt", "a") as file:

    # Append new data
    file.write("\nThis is new data.")
    file.write("\nLearning Python File Handling.")

print("Data appended successfully!")
