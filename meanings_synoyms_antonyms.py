import nltk
from nltk.corpus import wordnet
syn = wordnet.synsets("Turkey")
print(syn[1].definition())

#synonyms = []
#for syn in wordnet.synsets("cat"):
 #   for lemma in syn.lemmas():
  #      synonyms.append(lemma.name())
#print(synonyms)

"""
antonyms= []
for syn in wordnet.synsets("machine"):
    for lemma in syn.lemmas():
        if lemma.antonyms():
            antonyms.append(lemma.antonyms()[0].name())
print(antonyms)
"""