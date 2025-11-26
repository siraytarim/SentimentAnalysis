import nltk
nltk.download("wordnet")
nltk.download("vader_lexicon")
from nltk.stem import PorterStemmer,WordNetLemmatizer
from nltk.sentiment import SentimentIntensityAnalyzer
text =("Merhaba, bu videoya hoşgeldiniz.Bu video serisi ile NLTK kütüphanesi"
       "hakkında bilgilendirici bir içerik çekmeyi amaçladım. Umarım sizin"
       "için yararlı olur. İyi seyirler.")

demoWords = ["playing","happiness","going","go","do","doing","haved","coding","code"]

sentimentTex = "I love you but sometimes you make me angry"
sia = SentimentIntensityAnalyzer()
print(sia.polarity_scores(sentimentTex))


lemmatizer = WordNetLemmatizer()       # KELİMELERİ KÖKÜNE AYIRMAK İÇİN
stemmer = PorterStemmer()              # KELİME EKLERİ İÇİN

for word in demoWords:
 print(word,stemmer.stem(word),lemmatizer.lemmatize(word,"v"))