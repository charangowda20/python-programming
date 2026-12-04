#Open the source file in read mode
with open("copyfile.txt","r") as file1:
    # read the content
    content = file1.read()
    
#Open the destination file in write mode
with open("destination.txt", "w") as file2:
    #write the content
    file2.write(content)
    
print("File copied successfully!")