import joblib
from pathlib import Path
from .preprocess import prepare_input


MODEL_PATH = (
    Path(__file__).resolve().parent
    / "segmentation_pipeline.joblib"
)

model_bundle = joblib.load(MODEL_PATH)


def inference(data):

    customer = prepare_input(
        data["income"],
        data["spending_score"],
        model_bundle["features"]
    )

    cluster = int(
        model_bundle["pipeline"].predict(customer)[0]
    )

    segment = model_bundle["segment_names"][cluster]

    return {
        "cluster": cluster,
        "segment": segment
    }