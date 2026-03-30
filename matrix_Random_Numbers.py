import random

matrix = []

for i in range(3):
    row = []
    for j in range(3):
        row.append(random.randint(1,100))
    matrix.append(row)

for row in matrix:
    print(row)