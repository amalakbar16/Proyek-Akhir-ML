"""
prometheus_exporter.py - Prometheus Exporter untuk Monitoring Model ML
Proyek Akhir MSML - Muhammad Ikhlasul Amal Akbar

Kriteria 4 (Basic): Monitoring menggunakan Prometheus minimal 3 metriks
"""

from prometheus_client import start_http_server, Counter, Histogram, Gauge
import time
import random
import threading

# ==============================
# Definisi Metriks Prometheus
# ==============================

# Metriks 1: Total request prediksi
REQUEST_COUNT = Counter(
    'model_prediction_requests_total',
    'Total jumlah request prediksi yang diterima'
)

# Metriks 2: Latensi prediksi (dalam detik)
REQUEST_LATENCY = Histogram(
    'model_prediction_latency_seconds',
    'Waktu latensi prediksi model dalam detik',
    buckets=[0.01, 0.025, 0.05, 0.1, 0.25, 0.5, 1.0, 2.5, 5.0]
)

# Metriks 3: Jumlah error prediksi
ERROR_COUNT = Counter(
    'model_prediction_errors_total',
    'Total jumlah error saat prediksi'
)

# Metriks tambahan (untuk Grafana)
PREDICTION_RESULT = Counter(
    'model_prediction_result_total',
    'Total prediksi berdasarkan hasil',
    ['result']  # label: 'positive' atau 'negative'
)

MODEL_CONFIDENCE = Histogram(
    'model_prediction_confidence',
    'Confidence score prediksi model',
    buckets=[0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0]
)

ACTIVE_REQUESTS = Gauge(
    'model_active_requests',
    'Jumlah request yang sedang diproses'
)

MODEL_STATUS = Gauge(
    'model_status',
    'Status model (1 = running, 0 = stopped)'
)


def simulate_prediction():
    """Simulasi prediksi model untuk menghasilkan metriks"""
    while True:
        # Simulasi request masuk
        REQUEST_COUNT.inc()
        ACTIVE_REQUESTS.inc()
        MODEL_STATUS.set(1)
        
        # Simulasi latensi prediksi
        latency = random.uniform(0.01, 0.5)
        REQUEST_LATENCY.observe(latency)
        time.sleep(latency)
        
        # Simulasi hasil prediksi
        if random.random() < 0.05:  # 5% error rate
            ERROR_COUNT.inc()
        else:
            # Simulasi confidence
            confidence = random.uniform(0.5, 0.99)
            MODEL_CONFIDENCE.observe(confidence)
            
            # Simulasi hasil (positive/negative)
            if random.random() > 0.45:
                PREDICTION_RESULT.labels(result='positive').inc()
            else:
                PREDICTION_RESULT.labels(result='negative').inc()
        
        ACTIVE_REQUESTS.dec()
        
        # Jeda antar request
        time.sleep(random.uniform(1, 3))


if __name__ == '__main__':
    # Jalankan HTTP server untuk Prometheus pada port 8001
    start_http_server(8001)
    print("=" * 50)
    print("Prometheus Exporter berjalan pada port 8001")
    print("Akses metriks di: http://localhost:8001/metrics")
    print("=" * 50)
    
    # Jalankan simulasi prediksi di background
    sim_thread = threading.Thread(target=simulate_prediction, daemon=True)
    sim_thread.start()
    
    print("\nSimulasi prediksi berjalan...")
    print("Tekan Ctrl+C untuk berhenti.\n")
    
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nExporter dihentikan.")
