import numpy as np
import re
import nltk
from nltk.corpus import stopwords
from nltk.stem.porter import PorterStemmer
import sklearn
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

nltk.download("stopwords")
stopwords.words(("english"))

# DATA PROCESSING
import pandas as pd
column_names = ['target','id','date','flag','user','text']                        #columnları adlandırma
twitter_data = pd.read_csv(r"C:\Users\hp\Desktop\training.1600000.processed.noemoticon.csv\training.1600000.processed.noemoticon.csv",
                           names=column_names,encoding='ISO-8859-1',nrows=1000000)
twitter_data.shape                                                               #column ve row sayısını öğrenme
twitter_data.head()                                                              # ilk 5 satırını yazma

twitter_data.isnull().sum()                                               # kayıp değerleri görme
twitter_data['target'].value_counts()                                           # target column dağılımlarını görme
twitter_data.replace({'target':{4:1}}, inplace=True)                   # 4 target'ını 1 yaptık

#print(twitter_data['target'].value_counts())     # 0 => negative tweets, 1 => positive tweets

stop_words = set(stopwords.words('english'))
port_stem = PorterStemmer()
#STEMMING                                         kelime kökü
port_stem = PorterStemmer()
def stemming(content):
    stemmed_content = re.sub('[^a-zA-Z]', ',', content)
    stemmed_content = stemmed_content.lower()
    stemmed_content = stemmed_content.split()
    stemmed_content = [port_stem.stem(word) for  word in stemmed_content if not word in stop_words]
    stemmed_content = ' '.join(stemmed_content)
    return stemmed_content

twitter_data['stemmed_content'] = twitter_data['text'].apply(stemming)

#print(twitter_data.head())
#print(twitter_data['stemmed_content'])
#print(twitter_data['target'])

#seperating the data and label
X = twitter_data['stemmed_content'].values
Y = twitter_data['target'].values
#print(X)
#print(Y)

# verileri test ve eğitim verisi olarak böl
X_train , X_test, Y_train, Y_test = train_test_split(X,Y,test_size=0.2,stratify=Y, random_state=2)
#test_size verinin ne kadarının test için gösterir 0.2=%20

#print(X.shape,X_train.shape, X_test.shape)  #shape=toplam,train.shape=eğitim için kullanılacak,test.shape=test için kullanılacak veri sayısı
#print(X_train)

#FEATURE EXTRACTION: modeli eğitmeden önce text'i numerical değerlere çevireceğiz

# text to numerical data
vectorizer = TfidfVectorizer()
X_train = vectorizer.fit_transform(X_train)
X_test = vectorizer.transform(X_test)

#print((X_train))     #çıktıdaki coords değerleri kaçıncı tweet olduğunu verir.
#print(X_test)

#TRAINING TO MACHINE LEARNING MODEL
#Logistic Regression             classification model
model = LogisticRegression(max_iter=1000)
model.fit(X_train,Y_train)

#MODEL EVALUATION
X_train_prediction=model.predict(X_train)   #training data'nın doğruluk değeri
training_data_accuracy = accuracy_score(Y_train, X_train_prediction)
#print('Accuracy score on the training data:', training_data_accuracy)

X_test_prediction = model.predict(X_test)  #test data'nın göre doğruluk değeri
test_data_accuracy = accuracy_score(Y_test, X_test_prediction)
#print('Accuracy score on the test data:', test_data_accuracy) # train data ile test datasının doğruluğu ne kadar birbirine yakınca performans o kadar iyidir

# SAVING THE TRAINED MODEL
import pickle
filename = 'trained_model.sav'
#pickle.dump(model, open(filename, 'wb'))  # wb means is write binary

#USING THE SAVED MODEL FOR FUTURE PREDICTIONS
#loading the saved model
loaded_model = pickle.load(open('trained_model.sav','rb')) # rb means is read binary

#prediction
X_new = X_test[35]
print(Y_test[35])

prediction = model.predict(X_new)
print(prediction)

if (prediction[0] == 0):
    print('Negative tweet')
else:
    print('Positive tweet')