import pickle
from pathlib import Path

from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder

MODELS_DIR = Path(__file__).parent.parent / "backend" / "src" / "models"
MODELS_DIR.mkdir(parents=True, exist_ok=True)

iris = load_iris()
X, y = iris.data, iris.target

# Кодируем названия видов (setosa, versicolor, virginica), чтобы сервис
# возвращал название цветка, а не число 0/1/2.
y_names = iris.target_names[y]
encoder = LabelEncoder()
y_enc = encoder.fit_transform(y_names)

X_train, X_test, y_train, y_test = train_test_split(
    X, y_enc, test_size=0.2, random_state=42, stratify=y_enc
)

model = LogisticRegression(max_iter=200, random_state=42)
model.fit(X_train, y_train)
print("accuracy:", accuracy_score(y_test, model.predict(X_test)))

with open(MODELS_DIR / "logreg_model.pkl", "wb") as f:
    pickle.dump(model, f)
with open(MODELS_DIR / "encoder.pkl", "wb") as f:
    pickle.dump(encoder, f)

print("saved to:", MODELS_DIR)
