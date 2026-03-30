with open("file.txt","r") as f:
    lines = f.readlines()

with open("file.txt","w") as f:
    for line in lines:
        if line.strip():
            f.write(line)

print("Blank lines removed")