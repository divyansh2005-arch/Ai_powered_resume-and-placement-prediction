import pickle
import os

# path to model
MODEL_PATH = os.path.join("models", "placement_model.pkl")

# load model only once
model = None

def load_model():
    global model
    if model is None:
        with open(MODEL_PATH, "rb") as file:
            model = pickle.load(file)
    return model


def predict(features):

    model = load_model()

    prediction = model.predict([features])

    # get probability
    if hasattr(model, "predict_proba"):
        probability = model.predict_proba([features])[0][1]
    else:
        probability = 0.5

    return prediction[0], probability