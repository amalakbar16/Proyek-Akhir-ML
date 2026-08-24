"""
Inference.py - Script Inference/Serving Model ML
Proyek Akhir MSML - Muhammad Ikhlasul Amal Akbar

Kriteria 4 (Basic): Serving model pada environment local
"""

import mlflow
import mlflow.sklearn
import pandas as pd
import numpy as np
import os
import json

def find_latest_run(experiment_name="Heart_Disease_Prediction"):
    """Cari run terakhir dari experiment MLflow"""
    client = mlflow.tracking.MlflowClient()
    experiment = client.get_experiment_by_name(experiment_name)
    
    if experiment is None:
        raise ValueError(f"Experiment '{experiment_name}' tidak ditemukan. "
                         f"Pastikan sudah menjalankan modelling.py terlebih dahulu.")
    
    runs = client.search_runs(
        experiment_ids=[experiment.experiment_id],
        order_by=["start_time DESC"],
        max_results=1
    )
    
    if not runs:
        raise ValueError("Tidak ada run yang ditemukan.")
    
    return runs[0]

def load_model(run_id=None):
    """Load model dari MLflow"""
    if run_id:
        model_uri = f"runs:/{run_id}/model"
    else:
        # Cari run terakhir
        latest_run = find_latest_run()
        run_id = latest_run.info.run_id
        model_uri = f"runs:/{run_id}/model"
    
    print(f"Loading model dari run: {run_id}")
    model = mlflow.sklearn.load_model(model_uri)
    return model

def predict(model, input_data):
    """Lakukan prediksi"""
    predictions = model.predict(input_data)
    probabilities = model.predict_proba(input_data)
    
    results = []
    for i in range(len(predictions)):
        result = {
            "prediction": int(predictions[i]),
            "label": "Heart Disease" if predictions[i] == 1 else "Normal",
            "confidence": float(max(probabilities[i])),
            "probabilities": {
                "Normal": float(probabilities[i][0]),
                "Heart Disease": float(probabilities[i][1])
            }
        }
        results.append(result)
    
    return results

def main():
    """Main inference pipeline"""
    print("=" * 60)
    print("Heart Disease Prediction - Inference")
    print("=" * 60)
    
    # Load model
    model = load_model()
    
    # Load test data untuk contoh inference
    data_dir = "../Membangun_model/heart_disease_preprocessing"
    if not os.path.exists(data_dir):
        data_dir = "heart_disease_preprocessing"
    
    X_test = pd.read_csv(os.path.join(data_dir, "X_test.csv"))
    
    # Ambil 5 sampel untuk demo
    sample_data = X_test.head(5)
    
    print(f"\nInput data ({len(sample_data)} sampel):")
    print(sample_data.to_string())
    
    # Prediksi
    results = predict(model, sample_data)
    
    print(f"\n{'='*60}")
    print("Hasil Prediksi:")
    print(f"{'='*60}")
    for i, result in enumerate(results):
        print(f"\nSampel {i+1}:")
        print(f"  Prediksi   : {result['label']} ({result['prediction']})")
        print(f"  Confidence : {result['confidence']:.4f}")
        print(f"  Probabilitas Normal       : {result['probabilities']['Normal']:.4f}")
        print(f"  Probabilitas Heart Disease : {result['probabilities']['Heart Disease']:.4f}")
    
    # Simpan hasil ke JSON
    output_file = "inference_results.json"
    with open(output_file, "w") as f:
        json.dump(results, f, indent=2)
    print(f"\nHasil disimpan ke: {output_file}")

if __name__ == "__main__":
    main()
