import nltk
from nltk.corpus import wordnet

syn = wordnet.synsets("Light")            # KELİME TANIMI 1.,2. TANIM...
#print(syn[1].definition())

synonymus = []                           # EŞ ANLAMLI KELİMELER
for syn in wordnet.synsets("short"):
    for lemma in syn.lemmas():
        synonymus.append(lemma.name())
print(synonymus)

antonyms = [];                             # ZIT ANLAMLI KELİMELER
for syn in wordnet.synsets("big"):
    for lemma in syn.lemmas():
        if lemma.antonyms():
            antonyms.append(lemma.antonyms()[0].name())
print(antonyms)