import pandas as pd

file_path = r"C:\\Users\\Predator\\Desktop\\Data Class\\info.csv"

df = pd.read_csv(file_path)
print(df)
filter_mask = df["course"] == "Python"
print(filter_mask)
