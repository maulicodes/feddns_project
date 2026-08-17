# Federated DNS Threat Detection System (feddns_project)

An end-to-end, deep-learning-powered Intrusion Detection System designed to detect malicious DNS tunneling attacks within heavily imbalanced network logs. This system processes raw DNS traffic signals, mitigates class imbalance via SMOTE-Tomek link resampling, trains a 3-layer Multi-Layer Perceptron (MLP), and serves real-time threat predictions via a high-performance FastAPI backend.

---

## Project Overview

* **The Problem:** Real-world network traffic exhibits extreme class imbalance (over 99.6% benign vs. <0.4% malicious queries). Standard classifiers default to predicting the majority class, leaving security perimeters vulnerable.
* **The Solution:** A robust machine learning pipeline combining SMOTE-Tomek resampling to eliminate noisy boundary samples and a 3-Layer Deep Neural Network optimized to achieve an 87% Threat Recall on DNS tunneling vectors.

---

## Key Results & Model Metrics

* **Threat Recall:** 87% (Successfully identifies 87% of active malicious tunneling attempts, minimizing critical False Negatives).
* **Model Footprint:** 3,201 total parameters (~13 KB model size for lightweight edge deployment).
* **Optimization:** Binary Cross-Entropy loss optimized via the Adam optimizer.

---

## Repository Structure

```text
feddns_project/
├── build_smote_pipeline.py # SMOTE-Tomek resampling pipeline
├── clean_dns_logs.py       # Data parser & feature extraction
├── train_dnn.py            # Keras/TensorFlow DNN training script
├── server.py               # FastAPI server entry point
├── dns_dnn_model.h5        # Trained Keras model artifact
└── processed_data/         # Preprocessed NumPy datasets (.npy)
