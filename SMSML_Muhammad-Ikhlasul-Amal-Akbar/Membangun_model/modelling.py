"""
modelling.py - Training Model Machine Learning dengan MLflow Autolog
Proyek Akhir MSML - Muhammad Ikhlasul Amal Akbar

Kriteria 2 (Basic): Melatih model menggunakan MLflow autolog
"""

import mlflow
import mlflow.sklearn
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score
import os

def load_preprocessed_data(data_dir="heart_disease_preprocessing"):
    """Load dataset yang sudah dipreproses"""
    X_train = pd.read_csv(os.path.join(data_dir, "X_train.csv"))
    X_test = pd.read_csv(os.path.join(data_dir, "X_test.csv"))
    y_train = pd.read_csv(os.path.join(data_dir, "y_train.csv")).values.ravel()
    y_test = pd.read_csv(os.path.join(data_dir, "y_test.csv")).values.ravel()
    return X_train, X_test, y_train, y_test

def train_model():
    """Training model dengan MLflow autolog"""
    
    # Load data
    X_train, X_test, y_train, y_test = load_preprocessed_data()
    
    print(f"X_train shape: {X_train.shape}")
    print(f"X_test shape: {X_test.shape}")
    
    # Aktifkan MLflow autolog
    mlflow.sklearn.autolog()
    
    # Set experiment dan tracking URI lokal
    mlflow.set_tracking_uri("file:./mlruns")
    mlflow.set_experiment("Heart_Disease_Prediction")
    
    with mlflow.start_run(run_name="RandomForest_autolog"):
        # Training model
        model = RandomForestClassifier(
            n_estimators=100,
            max_depth=10,
            random_state=42,
            n_jobs=-1
        )
        model.fit(X_train, y_train)
        
        # Prediksi
        y_pred = model.predict(X_test)
        
        # Evaluasi
        accuracy = accuracy_score(y_test, y_pred)
        precision = precision_score(y_test, y_pred, average='weighted')
        recall = recall_score(y_test, y_pred, average='weighted')
        f1 = f1_score(y_test, y_pred, average='weighted')
        
        print(f"\n=== Hasil Evaluasi Model ===")
        print(f"Accuracy:  {accuracy:.4f}")
        print(f"Precision: {precision:.4f}")
        print(f"Recall:    {recall:.4f}")
        print(f"F1 Score:  {f1:.4f}")
        
        print(f"\nModel berhasil dilatih dan tersimpan di MLflow!")
        print(f"Jalankan 'mlflow ui' untuk melihat dashboard.")

if __name__ == "__main__":
    train_model()
