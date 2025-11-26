import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

plt.style.use('ggplot')

import nltk

df=pd.read_csv('C:/Users/hp/Desktop/Recipe Reviews and User Feedback Dataset.csv')
print(df.head())
"""
ax = df['stars'].value_counts().sort_index().plot(kind='bar',title='Count of Reviews By Star',figsize=(10,5))
ax.set_xlabel('Review Stars')
plt.show()
"""

#BASIC NLTK
example = df['text'][63]
tokens = (nltk.word_tokenize(example))
tokens[:10]
nltk.pos_tag(tokens)



