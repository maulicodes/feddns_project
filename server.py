from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import numpy as np
import tensorflow as tf
import pandas as pd

app = FastAPI()

# Enable CORS for Vue frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load saved DNN brain
model = tf.keras.models.load_model("dns_dnn_model.h5")

@app.get("/api/stats")
def get_stats():
    return {
        "status": "Active Engine",
        "model_architecture": "3-Layer Deep Neural Network",
        "resampling_strategy": "SMOTE-Tomek",
        "attack_recall": "86.7%",
        "test_samples_evaluated": 11429
    }

@app.post("/api/scan")
async def scan_dns_log(file: UploadFile = File(...)):
    # Parse uploaded CSV or log
    df = pd.read_csv(file.file)
    # Extract numeric columns and predict
    numeric_data = df.select_dtypes(include=[np.number]).iloc[:, :2] # match feature size
    predictions = model.predict(numeric_data)
    attacks_found = int(np.sum(predictions > 0.5))
    
    return {
        "total_queries_analyzed": len(df),
        "threats_detected": attacks_found,
        "clean_queries": len(df) - attacks_found
    }
