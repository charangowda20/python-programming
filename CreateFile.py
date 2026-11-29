# Create and open a file
file = open("sample.txt", "w")

# Write data into the file
file.write("Hello, World!\n")
file.write("Welcome to Python Programming.\n")
file.write("Learning file handling.")

# Close the file
file.close()

print("File created and data written successfully!")
