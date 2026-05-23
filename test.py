import joblib
import os

default_name = "diabetes_model.pkl"
alternate_name = "diabetes-dataset_pipeline.pkl"

model_path = default_name if os.path.exists(default_name) else alternate_name
model_loaded = joblib.load(model_path)

print(f"Model loaded from: {model_path}")