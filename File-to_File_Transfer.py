with open("file1.txt","r") as f1:
    content = f1.read()

with open("file2.txt","w") as f2:
    f2.write(content)

print("File copied")