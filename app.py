from flask import Flask,render_template
import csv
import os
print(os.getcwd())
print(os.path.exists("news.csv"))
# BASE_DIR=os.path.dirname(os.path.abspath(__file__))
# CSV_PATH=os.path.join(BASE_DIR,"news.csv")
app=Flask(__name__)
def read_news():
    article=[]
    with open("news.csv","r",encoding="utf-8") as file:
        reader=csv.reader(file)
        for row in reader:
            if row:
                article.append({
                    "title":row[0],
                    "link":row[1],
                    "summary":row[2]
                })
    print(f"total article read: {len(article)}")
    return article[-15:]
@app.route("/")
def home():
    article=read_news()
    return render_template("index.html",article=article)
if __name__ == "__main__":
    app.run(debug=True)