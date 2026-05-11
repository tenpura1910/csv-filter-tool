import pandas as pd

csv_data = """名前,点数
A,80
B,34
C,68
D,43
E,99"""

with open("input.csv", "w", encoding = "utf-8") as f:
    f.write(csv_data)

df = pd.read_csv("input.csv")

print("元のデータ")
print(df)
print("")

filtered_df = df[df["点数"] >= 60]
filtered_df.to_csv("output.csv", index = False, encoding="utf-8")

print("60点以上のデータ")
print(filtered_df)
