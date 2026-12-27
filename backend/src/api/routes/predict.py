from fastapi import APIRouter

from src.schemas.requests import IrisSpecies
from src.services.model import IrisClassifier

router = APIRouter()


@router.post("/predict/")
async def predict_iris(iris: IrisSpecies):
    """
    Предсказание цветка ириса по его параметрам.

    Args:
        iris (IrisSpecies): информация о цветке ириса.
    Returns:
        результат предсказания.
    """
    data = iris.model_dump(mode="json")
    result = IrisClassifier.predict_species(
        data["sepal_length"],
        data["sepal_width"],
        data["petal_length"],
        data["petal_width"],
    )
    return result
