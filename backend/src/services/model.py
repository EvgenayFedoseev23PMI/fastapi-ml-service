import pickle

from src.core.definitions import MODEL_DIR


class IrisClassifier:
    # Модель и энкодер загружаются один раз при импорте модуля
    with open(MODEL_DIR / "logreg_model.pkl", "rb") as f:
        model = pickle.load(f)
    with open(MODEL_DIR / "encoder.pkl", "rb") as f:
        encoder = pickle.load(f)

    @classmethod
    def predict_species(
        cls, sepal_length, sepal_width, petal_length, petal_width
    ):
        data_in = [[sepal_length, sepal_width, petal_length, petal_width]]
        prediction = cls.model.predict(data_in)
        prediction_label = cls.encoder.inverse_transform(prediction)
        return str(prediction_label[0])
