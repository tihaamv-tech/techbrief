import pandas as pd
from collections import Counter
import re
df =pd.read_csv("news.csv",names=["title","link","summary"])
print(df.head())
all_title=" ".join(df["title"])
stopwords = ["the", "a", "an", "and", "or", "in", "on", "at", "to", "for", 
             "of", "is", "are", "was", "with", "it", "its", "that", "this",
             "as", "by", "be", "has", "have", "from", "but", "not", "how",
             "after", "people", "game", "like", "more", "says", "just",
             "will", "they", "what", "when", "which", "your", "about",
             "over", "also", "been", "were", "than", "their", "would",
             "could", "year", "make", "time", "into", "come", "take","cars","raises","pope","search",]
words = re.findall(r'\b[a-zA-Z]{4,}\b', all_title.lower())
filtered = [word for word in words if word not in stopwords]
counter = Counter(filtered)

print("\n🔥 TOP 10 TRENDING KEYWORDS:\n")
for word, count in counter.most_common(10):
    print(f"{word} — {count} times")