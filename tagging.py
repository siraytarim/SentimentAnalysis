import nltk
import pandas as pd

nltk.download("vader_lexicon")
from nltk.sentiment import SentimentIntensityAnalyzer

sia = SentimentIntensityAnalyzer()

df = pd.read_csv("recipe.csv")
texts = df['text']
print(texts)
def tagging(reviews):
    i = 1
    for sonuc in texts:
        scores = sia.polarity_scores(sonuc)
        compound = scores["compound"]

        if compound >= 0.05:
            print(i,". cümle", "pozitif")
        elif compound <= -0.05:
            print( i,". cümle","negatif")
        else:
            print(i,". cümle","nötr")

        i+=1;

tagging(texts)
