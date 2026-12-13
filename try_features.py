"""Train three models on dataset_B_05_2020.csv (columns: url, status) and save the best."""
import joblib
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import ConfusionMatrixDisplay, classification_report, f1_score
from sklearn.model_selection import GroupShuffleSplit
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier

from features import extract_features, parse

# 1. Load and clean
df = pd.read_csv("dataset_B_05_2020.csv").dropna(subset=["url", "status"]).drop_duplicates("url")


def safe_features(url):
    try:
        return extract_features(url)
    except ValueError:  # badly formed URL
        return None


rows = df["url"].map(safe_features)
df, rows = df[rows.notna()], rows[rows.notna()]

# 2. Features and labels (1 = phishing)
X = pd.DataFrame(rows.tolist())
y = (df["status"].str.lower() == "phishing").astype(int).to_numpy()
hosts = df["url"].map(lambda u: parse(u).hostname or u)

# 3. Split so the same website is never in both train and test
split = GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=42)
train_i, test_i = next(split.split(X, y, groups=hosts))
X_train, X_test, y_train, y_test = X.iloc[train_i], X.iloc[test_i], y[train_i], y[test_i]

# 4. Train and compare
models = {
    "Logistic Regression": make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000)),
    "Decision Tree": DecisionTreeClassifier(max_depth=10, random_state=42),
    "Random Forest": RandomForestClassifier(n_estimators=200, random_state=42),
}
scores = {}
for name, model in models.items():
    model.fit(X_train, y_train)
    pred = model.predict(X_test)
    scores[name] = f1_score(y_test, pred)
    print(f"\n=== {name} ===")
    print(classification_report(y_test, pred, target_names=["legitimate", "phishing"], digits=3))

# 5. Save the best model and charts for the report
# (For a stricter study, pick the model with cross-validation on the training set.)
best = max(scores, key=scores.get)
joblib.dump(models[best], "model.pkl")
print("Best model:", best)

ConfusionMatrixDisplay.from_estimator(
    models[best], X_test, y_test, display_labels=["legitimate", "phishing"])
plt.title(best)
plt.tight_layout()
plt.savefig("confusion_matrix.png")

plt.figure()
pd.Series(scores).plot.barh(title="F1 score by model")
plt.tight_layout()
plt.savefig("model_comparison.png")

forest = models["Random Forest"]
plt.figure(figsize=(7, 5))
pd.Series(forest.feature_importances_, index=X.columns).sort_values().plot.barh(
    title="Feature importance (Random Forest)")
plt.tight_layout()
plt.savefig("feature_importance.png")