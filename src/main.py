import pandas as pd
from src.keyword_extractor import extract_keywords

df = pd.read_csv("data/posts.csv")

df["Keywords"] = df["Text"].apply(extract_keywords)

print(df)

df.to_csv("data/output.csv", index=False)