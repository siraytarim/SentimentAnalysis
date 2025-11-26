import re

import numpy as np
import pandas as pd

dataset = pd.read_csv("C:\\Users\\hp\\Desktop\\Recipe Reviews and User Feedback Dataset.csv")
dataset.shape
#print(dataset.head())

import nltk
#nltk.download('stopwords')
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer
ps = PorterStemmer()

stop_words= stopwords.words("english")
stop_words.remove("not")

corpus = []
for i in range(0,900):
    review = re.sub("[^a-zA-Z]"," ",dataset["text"][i])
    review= review.lower()
    review = review.split()
    review = [ps.stem(word) for word in review if not word in set(stop_words)]
    review = ' '.join(review)
    corpus.append(review)

#print(corpus)

import sklearn
from sklearn.feature_extraction.text import CountVectorizer
cv= CountVectorizer(max_features=1000)
X = cv.fit_transform(corpus).toarray()
y = dataset.iloc[:,-1].values

import pickle
bow_path = "C:\\Users\\hp\\Desktop\\Recipe Reviews and User Feedback Dataset.csv"
pickle.dump(cv, open(bow_path,"wb"))