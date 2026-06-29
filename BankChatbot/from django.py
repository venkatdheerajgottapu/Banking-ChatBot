from django.shortcuts import render
from django.template import RequestContext
from django.contrib import messages
from django.http import HttpResponse
import os
import pandas as pd
import numpy as np
import pickle
from sklearn.feature_extraction.text import TfidfVectorizer
import pymysql
from numpy import dot
from numpy.linalg import norm
from django.core.files.storage import FileSystemStorage
from datetime import date
from string import punctuation
from nltk.corpus import stopwords
import nltk
from nltk.stem import WordNetLemmatizer
from nltk.stem import PorterStemmer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn import svm

# ---------------- GLOBAL VARIABLES ----------------
global uname, tfidf_vectorizer, scaler
global X_train, X_test, y_train, y_test

accuracy, precision, recall, fscore = [], [], [], []

# ---------------- DATA LOADING ----------------
dataset = pd.read_csv("Dataset/BankFAQs.csv")
dataset = dataset.dropna()

labels = np.unique(dataset['Class'])
le = LabelEncoder()
dataset['Class'] = le.fit_transform(dataset['Class'].astype(str))

question = np.load("model/question.npy")
answer = np.load("model/answer.npy")
Y = np.load("model/Y.npy")

stop_words = set(stopwords.words('english'))
lemmatizer = WordNetLemmatizer()
ps = PorterStemmer()

# ---------------- TEXT CLEANING ----------------
def cleanText(doc):
    tokens = doc.split()
    table = str.maketrans('', '', punctuation)

    tokens = [w.translate(table) for w in tokens]
    tokens = [w for w in tokens if w.isalpha()]
    tokens = [w for w in tokens if w not in stop_words]
    tokens = [w for w in tokens if len(w) > 1]

    tokens = [ps.stem(w) for w in tokens]
    tokens = [lemmatizer.lemmatize(w) for w in tokens]

    return " ".join(tokens)

# ---------------- TF-IDF ----------------
tfidf_vectorizer = TfidfVectorizer(
    stop_words=stop_words,
    use_idf=True,
    max_features=600
)

tfidf_X = tfidf_vectorizer.fit_transform(question).toarray()
X = tfidf_X

X_train, X_test, y_train, y_test = train_test_split(X, Y, test_size=0.2)

# ---------------- METRICS ----------------
def calculateMetrics(algorithm, predict, y_test):
    global accuracy, precision, recall, fscore

    accuracy.append(accuracy_score(y_test, predict) * 100)
    precision.append(precision_score(y_test, predict, average='macro') * 100)
    recall.append(recall_score(y_test, predict, average='macro') * 100)
    fscore.append(f1_score(y_test, predict, average='macro') * 100)

# ---------------- MODELS ----------------
knn = KNeighborsClassifier(n_neighbors=2)
knn.fit(X_train, y_train)
predict = knn.predict(X_test)
calculateMetrics("KNN", predict, y_test)

rf = RandomForestClassifier()
rf.fit(X_train, y_train)
predict = rf.predict(X_test)
calculateMetrics("Random Forest", predict, y_test)

svm_cls = svm.SVC()
svm_cls.fit(X_train, y_train)
predict = svm_cls.predict(X_test)
calculateMetrics("SVM", predict, y_test)

# ---------------- CHATBOT ----------------
def ChatData(request):
    if request.method == 'GET':
        global answer, tfidf_vectorizer, X

        user_question = request.GET.get('mytext', False)
        query = cleanText(user_question.lower().strip())

        testData = tfidf_vectorizer.transform([query]).toarray()[0]

        output = "Sorry! unable to answer"
        index = -1
        max_score = 0

        for i in range(len(X)):
            score = dot(X[i], testData) / (norm(X[i]) * norm(testData))
            if score > max_score:
                max_score = score
                index = i

        if index != -1:
            output = answer[index]
            saveInteraction(user_question, output)

        return HttpResponse("Chatbot: " + output, content_type="text/plain")

# ---------------- SAVE CHAT ----------------
def saveInteraction(user_question, output):
    global uname
    today = str(date.today())

    con = pymysql.connect(host='127.0.0.1', user='root',
                          password='root', database='BankChatbot')

    with con:
        cur = con.cursor()
        cur.execute("SELECT MAX(interact_id) FROM interaction")
        row = cur.fetchone()
        interact_id = (row[0] + 1) if row[0] else 1

        cur.execute("""
            INSERT INTO interaction(interact_id, username, question, answer, interact_date)
            VALUES (%s, %s, %s, %s, %s)
        """, (interact_id, uname, user_question, output, today))

        con.commit()

# ---------------- AUTH ----------------
def UserLoginAction(request):
    if request.method == 'POST':
        global uname
        username = request.POST.get('t1')
        password = request.POST.get('t2')

        con = pymysql.connect(host='127.0.0.1', user='root',
                              password='root', database='BankChatbot')

        with con:
            cur = con.cursor()
            cur.execute("SELECT * FROM register")

            for row in cur.fetchall():
                if row[0] == username and row[1] == password:
                    uname = username
                    return render(request, 'UserScreen.html', {'data': 'welcome ' + username})

        return render(request, 'UserLogin.html', {'data': 'login failed'})