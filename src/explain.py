import joblib
import numpy as np

model = joblib.load("models/phishing_model.pkl")
vectorizer = joblib.load("models/vectorizer.pkl")

feature_names = np.array(vectorizer.get_feature_names_out())
coefficients = model.coef_[0]

top_phishing = feature_names[np.argsort(coefficients)[-20:]]
top_legit = feature_names[np.argsort(coefficients)[:20]]

print("Top phishing indicators:")
for word in reversed(top_phishing):
    print(word)

print("\nTop legitimate indicators:")
for word in top_legit:
    print(word)