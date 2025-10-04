# Spam Detector App

A simple spam detection web app built with **Flask** and **Naive Bayes**. This project uses a dataset of SMS messages, cleans and vectorizes the text using TF-IDF, and then applies a Naive Bayes classifier to detect whether a given message is spam or ham. A web interface built with Flask allows users to type a message and check if it is spam.

## Run locally

Clone the repository with `git clone https://github.com/your-username/spam-detector.git` and `cd spam-detector`. (Replace `your-username` with your actual GitHub username.) Optionally create a virtual environment using `python -m venv venv` and activate it with `source venv/bin/activate` on Linux/Mac or `venv\Scripts\activate` on Windows. Install the required libraries with `pip install -r requirements.txt`. Start the server by running `python t_model.py`. Once the server is running, open [http://127.0.0.1:5000](http://127.0.0.1:5000) in your browser to use the app.

## Files

- `t_model.py` → Flask app that serves the web interface and prediction endpoint  
- `model.py` → trains and saves the spam detection model  
- `index.html` → frontend HTML template (in the `templates` folder)  
- `spam_model.pkl`, `vectorizer.pkl` → trained model and vectorizer files (ignored in git)

