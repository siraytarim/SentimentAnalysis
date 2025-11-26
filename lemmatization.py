import nltk
nltk.download("wordnet")
nltk.download("vader_lexicon")
from nltk.stem import PorterStemmer, WordNetLemmatizer
from nltk.sentiment import SentimentIntensityAnalyzer

"""
text = "Welcome you to programming knowledge Let's start with our first tutorial on NLTK. We shall learn the basic s of NLTK here."
demoWords= ["playing","happiness","going","go","doing","yes","no","I","having","had","haved","coding","programming","code","program"]
"""
"""
lemmatizer =WordNetLemmatizer()
stemmer= PorterStemmer()

for word in demoWords:
    # word stem lemmatize
    print(word,stemmer.stem(word),lemmatizer.lemmatize(word,"v"))
"""

sia = SentimentIntensityAnalyzer()

"""
def get_sentiment(text):
    # Cümlenin duygu analizini yap
    scores = sia.polarity_scores(text)
    compound = scores['compound']

    if compound >= 0.05:
        return "Pozitif"
    elif compound <= -0.05:
        return "Negatif"
    else:
          return "Nötr"

    print(get_sentiment("Bu harika bir gün!"))
"""
def get_sentiment(text):
        # Cümlenin duygu analizini yap
        scores = sia.polarity_scores(text)
        print(scores)
        compound = scores['compound']

        # compound değerine göre etiketi belirle
        if compound >= 0.05:
            return "Pozitif"
        elif compound <= -0.05:
            return "Negatif"
        else:
            return "Nötr"

    # Örnek cümlelerle testi yapalım
print(get_sentiment("I LOVE THIS"))