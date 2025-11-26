import nltk
nltk.download("stopwords")

from nltk.corpus import stopwords

text =("Merhaba, bu videoya hoşgeldiniz.Bu video serisi ile NLTK kütüphanesi"
       "hakkında bilgilendirici bir içerik çekmeyi amaçladım. Umarım sizin"
       "için yararlı olur. İyi seyirler.")
demoWords = ["oynamak","oyun","yap","yapmak",
             "mutlu","mutluluk","geldi","geliyor"]

stop_words = set(stopwords.words("Turkish"))
#print(stop_words)

from nltk.tokenize import word_tokenize,sent_tokenize
tokenize_words = word_tokenize(text)
#print(tokenize_words)

tokenize_words_without_stop_words = []
for word in  tokenize_words:
    if word not in stop_words:
        tokenize_words_without_stop_words.append(word)
print("Bu cümledeki stop wordler:", set(tokenize_words) - set(tokenize_words_without_stop_words))
print("Stop wordlerin çıkarılmış hali:", tokenize_words_without_stop_words)
print("Bütün kelimeleri içeren cümle:", tokenize_words)
