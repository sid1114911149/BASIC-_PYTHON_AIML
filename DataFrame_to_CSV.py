import pandas as pd

data = {"Name":["A","B"], "Marks":[80,90]}

df = pd.DataFrame(data)

df.to_csv("students.csv", index=False)

print("CSV file saved")