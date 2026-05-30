import feedparser
import csv
import os
urls =["https://feeds.bbci.co.uk/news/technology/rss.xml","https://techcrunch.com/feed/","https://www.theverge.com/rss/index.xml"]
tech_keywords = [
    "ai", "technology", "software", "cyber", "data", 
    "python", "apple", "google", "robot", "computer",
    "internet", "digital", "hack", "security", "chip",
    "microsoft", "samsung", "smartphone", "coding", "algorithm"
]
print("TODAY'S TECH NEWS\n")
existing=set()
if os.path.exists("news.csv"):
   with open("news.csv","r",encoding="utf-8") as file:
      reader=csv.reader(file)
      for row in reader:
         if row:
            existing.add(row[0])

with open("news.csv","a",newline="",encoding="utf-8") as file:
    writer=csv.writer(file)
    new_count=0
    for url in urls:
      feed=feedparser.parse(url)
      for article in feed.entries[:5]:
       title_lower=article.title.lower()
       is_tech=sum(keyword in title_lower for keyword in tech_keywords) >=2
       if article.title not in existing:
         print(article.title)
         print(article.link)
         print(article.summary)
         print("---")
         writer.writerow([article.title, article.link, article.summary])
         new_count+=1
print(f"\n {new_count} new articles saved!")