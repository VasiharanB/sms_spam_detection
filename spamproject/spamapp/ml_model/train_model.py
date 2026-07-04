import pandas as pd
import joblib
import re
import nltk

from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import accuracy_score

from sklearn.svm import SVC
from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier

# Download NLTK data (runs only first time)
nltk.download("stopwords")
nltk.download("wordnet")

# Text preprocessing setup
lemmatizer = WordNetLemmatizer()
stop_words = set(stopwords.words("english"))

def preprocess(text):
    text = text.lower()
    text = re.sub(r"http\S+", "", text)      # remove links
    text = re.sub(r"[^a-zA-Z]", " ", text)   # remove numbers/symbols
    words = text.split()
    words = [w for w in words if w not in stop_words]
    words = [lemmatizer.lemmatize(w) for w in words]
    return " ".join(words)

# Load dataset
df = pd.read_csv("sms.tsv", sep="\t", names=["label", "message"])

# Remove duplicates
df.drop_duplicates(inplace=True)

# Show dataset distribution
print(df["label"].value_counts())

# Apply preprocessing
df["message"] = df["message"].apply(preprocess)

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    df["message"],
    df["label"],
    test_size=0.2,
    random_state=42,
    stratify=df["label"]
)

# Define models
models = {
    "Naive Bayes": MultinomialNB(),
    "Logistic Regression": LogisticRegression(max_iter=1000),
    "SVM": SVC(kernel="linear", probability=True, class_weight="balanced"),
    "Random Forest": RandomForestClassifier()
}

best_model = None
best_accuracy = 0
best_name = ""

# Train each model
for name, classifier in models.items():

    pipeline = Pipeline([
        ("tfidf", TfidfVectorizer(
            stop_words="english",
            ngram_range=(1,2),
            max_features=5000
        )),
        ("classifier", classifier)
    ])

    pipeline.fit(X_train, y_train)

    pred = pipeline.predict(X_test)

    acc = accuracy_score(y_test, pred)

    print(f"{name} Accuracy:", acc)

    if acc > best_accuracy:
        best_accuracy = acc
        best_model = pipeline
        best_name = name

# Show best model
print("\nBest Model:", best_name)
print("Best Accuracy:", best_accuracy)

# Save best model
joblib.dump(best_model, "spam_model.pkl")

print("Best model saved!")