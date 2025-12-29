import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report
from scipy.sparse import hstack

from src.features import extract_security_features

# Load data
df = pd.read_csv("data/emails.csv")

X_text = df["text"]
y = df["label"]

# Extract security features
security_features = X_text.apply(extract_security_features)
security_df = pd.DataFrame(list(security_features))

# Train/test split
X_text_train, X_text_test, X_sec_train, X_sec_test, y_train, y_test = train_test_split(
    X_text, security_df, y, test_size=0.2, random_state=42, stratify=y
)

# TF-IDF
vectorizer = TfidfVectorizer(
    ngram_range=(1, 2),
    stop_words="english",
    min_df=5
)

X_text_train_vec = vectorizer.fit_transform(X_text_train)
X_text_test_vec = vectorizer.transform(X_text_test)

# Combine text + security features
X_train = hstack([X_text_train_vec, X_sec_train.values])
X_test = hstack([X_text_test_vec, X_sec_test.values])

# Model
model = LogisticRegression(
    max_iter=1000,
    class_weight="balanced"
)

model.fit(X_train, y_train)

# Evaluation
y_pred = model.predict(X_test)
print(classification_report(y_test, y_pred))

# Save
joblib.dump(model, "models/phishing_model.pkl")
joblib.dump(vectorizer, "models/vectorizer.pkl")