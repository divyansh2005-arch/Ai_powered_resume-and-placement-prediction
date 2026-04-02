import pickle
import os

# Path to the trained model
MODEL_PATH = os.path.join("models", "placement_model.pkl")

# Load the model
with open(MODEL_PATH, "rb") as f:
    model = pickle.load(f)

print("\nModel loaded successfully")
print("Model type:", type(model))

# Show classes learned by the model
if hasattr(model, "classes_"):
    print("Classes learned by model:", model.classes_)

# -----------------------------
# Test feature inputs (8 features)
# -----------------------------
test_samples = [

    # Very weak resume
    [1,0,0,0,0,0,0,0],

    # Medium resume
    [3,0,1,1,0,0,1,0],

    # Good resume
    [6,1,2,1,1,0,1,0],

    # Very strong resume
    [10,1,5,2,1,1,1,1]

]

print("\nTesting model predictions...\n")

for sample in test_samples:

    prediction = model.predict([sample])
    probability = model.predict_proba([sample])

    print("Input features:", sample)
    print("Prediction:", prediction[0])
    print("Probability:", probability)
    print("-----------------------------")