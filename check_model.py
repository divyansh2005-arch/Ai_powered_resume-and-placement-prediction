import pickle

model = pickle.load(open("models/placement_model.pkl","rb"))

print("Model:", model)

print("Classes:", model.classes_)

print("Number of features expected:", model.n_features_in_)