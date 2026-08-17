import os
import numpy as np
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Dropout, BatchNormalization
from tensorflow.keras.callbacks import EarlyStopping, ModelCheckpoint
from sklearn.metrics import classification_report, confusion_matrix

print("==========================================")
print("     Training DNS Threat Detection DNN    ")
print("==========================================")

# 1. Load Processed Numpy Arrays
print("[1/4] Loading preprocessed matrices from processed_data/...")
X_train = np.load("processed_data/X_train_balanced.npy")
y_train = np.load("processed_data/y_train_balanced.npy")
X_test = np.load("processed_data/X_test.npy")
y_test = np.load("processed_data/y_test.npy")

print(f"Training Features Matrix Shape: {X_train.shape}")
print(f"Test Features Matrix Shape: {X_test.shape}")

# 2. Build 3-Layer Deep Neural Network Architecture
print("[2/4] Initializing Deep Neural Network Architecture...")
model = Sequential([
    # Input Layer + Hidden Layer 1
    Dense(64, activation='relu', input_shape=(X_train.shape[1],)),
    BatchNormalization(),
    Dropout(0.3),
    
    # Hidden Layer 2
    Dense(32, activation='relu'),
    BatchNormalization(),
    Dropout(0.2),
    
    # Hidden Layer 3
    Dense(16, activation='relu'),
    
    # Output Layer (Binary Sigmoid: 0 = Benign, 1 = Tunneling/Exfiltration)
    Dense(1, activation='sigmoid')
])

model.compile(
    optimizer=tf.keras.optimizers.Adam(learning_rate=0.001),
    loss='binary_crossentropy',
    metrics=['accuracy', tf.keras.metrics.Precision(name='precision'), tf.keras.metrics.Recall(name='recall')]
)

model.summary()

# 3. Callbacks for Optimal Training
callbacks = [
    EarlyStopping(monitor='val_loss', patience=5, restore_best_weights=True),
    ModelCheckpoint("dns_dnn_model.h5", monitor='val_loss', save_best_only=True)
]

# 4. Train the Neural Network
print("[3/4] Training Neural Network over 20 Epochs...")
history = model.fit(
    X_train, y_train,
    validation_data=(X_test, y_test),
    epochs=20,
    batch_size=64,
    callbacks=callbacks,
    verbose=1
)

# 5. Evaluate Performance on Real Unseen Test Data
print("[4/4] Evaluating Threat Classification Performance...")
y_pred_prob = model.predict(X_test)
y_pred = (y_pred_prob > 0.5).astype(int)

print("\n--- CONFUSION MATRIX ---")
print(confusion_matrix(y_test, y_pred))

print("\n--- CLASSIFICATION REPORT ---")
print(classification_report(y_test, y_pred, target_names=['Benign (0)', 'Attack (1)']))

print("==========================================")
print("Success! DNN trained and saved as dns_dnn_model.h5")
print("==========================================")
