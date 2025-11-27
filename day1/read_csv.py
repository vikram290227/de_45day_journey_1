import pandas as pd
from pathlib import Path


csv_path = "/Users/vickysriram/de_45day_journey_1/day1/sample.csv"

print(f"Reading CSV from: {csv_path}")

df = pd.read_csv(csv_path)
print("Dataframe head:")
print(df.head())


