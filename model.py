
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import string
import nltk
nltk.download('stopwords')
from nltk.corpus import stopwords
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score
from imblearn.over_sampling import RandomOverSampler
import os
from flask import Flask, request, jsonify, render_template
import joblib

app = Flask(__name__)

url = "https://raw.githubusercontent.com/justmarkham/pycon-2016-tutorial/master/data/sms.tsv"

df = pd.read_csv(url, sep='\t', header=None, names=['label', 'message'])
df.head()

stop_words = set(stopwords.words('english'))
def clean_text(rose):
  rose = rose.lower()
  andrew = ''.join([char for char in rose if char not in string.punctuation])
  lily = andrew.split()
  cam = [word for word in lily if word not in stop_words]
  return ' '.join(cam)

df['cleaned_message'] = df['message'].apply(clean_text)

tf = TfidfVectorizer()

X = tf.fit_transform(df['cleaned_message'])
y = df['label'].map({'ham':0, 'spam':1})

ros = RandomOverSampler(random_state=42)
X_resampled, y_resampled = ros.fit_resample(X, y)

model = MultinomialNB()
model.fit(X_resampled, y_resampled)


joblib.dump(tf, "vectorizer.pkl")
joblib.dump(model, "spam_model.pkl")


  
