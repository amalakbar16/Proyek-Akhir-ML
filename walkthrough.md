# Walkthrough — Proyek Akhir MSML

## ✅ Struktur Proyek Sudah Dibuat

Semua file skeleton sudah dibuat di `c:\laragon\www\Proyek-Akhir-ML\`:

```
Proyek-Akhir-ML/
├── Eksperimen_SML_Muhammad-Ikhlasul-Amal-Akbar/   ← Repo GitHub 1
│   └── preprocessing/
│       └── Eksperimen_Muhammad-Ikhlasul-Amal-Akbar.ipynb
│
├── SMSML_Muhammad-Ikhlasul-Amal-Akbar/             ← Folder Submission (ZIP)
│   ├── Eksperimen_SML_Muhammad-Ikhlasul-Amal-Akbar.txt
│   ├── Workflow-CI.txt
│   ├── Membangun_model/
│   │   ├── modelling.py
│   │   └── requirements.txt
│   └── Monitoring dan Logging/
│       ├── 1.bukti_serving/
│       ├── 2.prometheus.yml
│       ├── 3.prometheus_exporter.py
│       ├── 4.bukti monitoring Prometheus/
│       ├── 5.bukti monitoring Grafana/
│       ├── 6.bukti alerting Grafana/
│       └── 7.Inference.py
│
└── Workflow-CI/                                     ← Repo GitHub 2
    ├── .github/workflows/
    │   └── ml-ci.yml
    └── MLProject/
        ├── MLProject
        ├── conda.yaml
        └── modelling.py
```

---

## Langkah 1: Setup Environment (Manual)

Buka terminal/PowerShell di folder `c:\laragon\www\Proyek-Akhir-ML` dan jalankan:

```powershell
# 1. Buat virtual environment
python -m venv venv

# 2. Aktifkan virtual environment
.\venv\Scripts\Activate.ps1

# 3. Install dependencies
pip install pandas numpy scikit-learn mlflow==2.19.0 matplotlib seaborn prometheus_client
```

> [!NOTE]
> Jika `mlflow==2.19.0` tidak kompatibel dengan Python 3.9, coba `pip install mlflow` (versi terbaru yang kompatibel).

---

## Langkah 2: Download Dataset

### Opsi A: Download dari Kaggle (Manual)
1. Kunjungi: https://www.kaggle.com/datasets/fedesoriano/heart-failure-prediction
2. Klik **Download** → file `heart.csv`
3. Letakkan di:
   ```
   Eksperimen_SML_Muhammad-Ikhlasul-Amal-Akbar/heart_disease_raw/heart.csv
   ```

### Opsi B: Download via Kaggle CLI
```powershell
pip install kaggle
kaggle datasets download -d fedesoriano/heart-failure-prediction -p Eksperimen_SML_Muhammad-Ikhlasul-Amal-Akbar/heart_disease_raw/ --unzip
```

---

## Langkah 3: Jalankan Notebook Eksperimen (Kriteria 1)

### Opsi A: Google Colab (Direkomendasikan)
1. Upload notebook ke Google Colab
2. Upload juga `heart.csv` ke Colab
3. Jalankan semua cell dari atas ke bawah
4. Pastikan **tidak ada error** di semua cell
5. Download notebook yang sudah dijalankan (berisi output)
6. Download folder `heart_disease_preprocessing/` (output preprocessing)

### Opsi B: Jupyter Notebook Lokal
```powershell
# Aktifkan venv terlebih dahulu
.\venv\Scripts\Activate.ps1

# Install Jupyter
pip install jupyter

# Jalankan Jupyter
cd Eksperimen_SML_Muhammad-Ikhlasul-Amal-Akbar/preprocessing
jupyter notebook Eksperimen_Muhammad-Ikhlasul-Amal-Akbar.ipynb
```

> [!IMPORTANT]
> Setelah menjalankan notebook, **copy** folder `heart_disease_preprocessing/` ke:
> - `SMSML_Muhammad-Ikhlasul-Amal-Akbar/Membangun_model/heart_disease_preprocessing/`
> - `Workflow-CI/MLProject/heart_disease_preprocessing/`

---

## Langkah 4: Training Model dengan MLflow (Kriteria 2)

```powershell
# Aktifkan venv
.\venv\Scripts\Activate.ps1

# Pindah ke folder Membangun_model
cd SMSML_Muhammad-Ikhlasul-Amal-Akbar/Membangun_model

# Jalankan training
python modelling.py

# Jalankan MLflow UI
mlflow ui
```

Setelah MLflow UI berjalan:
1. Buka browser → http://127.0.0.1:5000
2. **Screenshot dashboard** → simpan sebagai `screenshoot_dashboard.jpg`
3. Klik run → lihat artefak → **Screenshot** → simpan sebagai `screenshoot_artifak.jpg`
4. Letakkan kedua screenshot di folder `Membangun_model/`

> [!IMPORTANT]
> Screenshot harus menunjukkan alamat **localhost** atau **127.0.0.1** di browser.

---

## Langkah 5: Setup GitHub Repositories (Kriteria 1 & 3)

### Repository 1: Eksperimen
```powershell
cd Eksperimen_SML_Muhammad-Ikhlasul-Amal-Akbar

git init
git add .
git commit -m "Initial commit: Eksperimen Heart Disease ML"
git branch -M main
git remote add origin https://github.com/<username-github>/Eksperimen_SML_Muhammad-Ikhlasul-Amal-Akbar.git
git push -u origin main
```

### Repository 2: Workflow-CI
```powershell
cd Workflow-CI

git init
git add .
git commit -m "Initial commit: Workflow CI MLflow Project"
git branch -M main
git remote add origin https://github.com/<username-github>/Workflow-CI.git
git push -u origin main
```

> [!IMPORTANT]
> - Kedua repository harus **PUBLIC**
> - Update link di file `Eksperimen_SML_Muhammad-Ikhlasul-Amal-Akbar.txt` dan `Workflow-CI.txt`
> - Setelah push ke Workflow-CI, cek tab **Actions** di GitHub untuk memastikan CI berjalan ✅

---

## Langkah 6: Monitoring dengan Prometheus (Kriteria 4)

### 6a. Serving Model
```powershell
# Aktifkan venv
.\venv\Scripts\Activate.ps1

# Serve model (dari folder Membangun_model)
cd SMSML_Muhammad-Ikhlasul-Amal-Akbar/Membangun_model
mlflow models serve -m runs:/<RUN_ID>/model -p 5001 --no-conda
```

> Ganti `<RUN_ID>` dengan run ID dari MLflow UI. Screenshot terminal yang menunjukkan serving berjalan → simpan di `1.bukti_serving/`

### 6b. Jalankan Prometheus Exporter
```powershell
# Di terminal baru
cd SMSML_Muhammad-Ikhlasul-Amal-Akbar/"Monitoring dan Logging"
python 3.prometheus_exporter.py
```

### 6c. Install & Jalankan Prometheus
1. Download Prometheus dari https://prometheus.io/download/
2. Ekstrak ke folder tertentu
3. Copy `2.prometheus.yml` ke folder Prometheus
4. Jalankan:
```powershell
.\prometheus.exe --config.file=2.prometheus.yml
```
5. Buka http://localhost:9090
6. **Screenshot** setiap metriks (minimal 3):
   - `model_prediction_requests_total`
   - `model_prediction_latency_seconds`
   - `model_prediction_errors_total`
7. Simpan di folder `4.bukti monitoring Prometheus/`:
   - `1.monitoring_prediction_requests_total.jpg`
   - `2.monitoring_prediction_latency_seconds.jpg`
   - `3.monitoring_prediction_errors_total.jpg`

---

## Langkah 7: Monitoring dengan Grafana (Kriteria 4)

1. Download & Install Grafana dari https://grafana.com/grafana/download
2. Jalankan Grafana → buka http://localhost:3000
3. Login (default: admin/admin)
4. **Add Data Source** → Prometheus → URL: http://localhost:9090
5. **Create Dashboard** → **NAMA DASHBOARD: `mikhlasulamala`**
6. Tambahkan panel untuk setiap metriks (minimal 3, sama dengan Prometheus)
7. **Screenshot** setiap panel monitoring → simpan di `5.bukti monitoring Grafana/`

> [!IMPORTANT]
> Nama dashboard **HARUS** `mikhlasulamala` (username Dicoding Anda). Ini akan terlihat di screenshot dan diverifikasi reviewer.

---

## Langkah 8: ZIP & Submit

```powershell
# Buat ZIP file
Compress-Archive -Path "SMSML_Muhammad-Ikhlasul-Amal-Akbar\*" -DestinationPath "SMSML_Muhammad-Ikhlasul-Amal-Akbar.zip"
```

### Checklist Sebelum Submit:
- [ ] Notebook sudah dijalankan tanpa error (semua cell ada output)
- [ ] Folder `heart_disease_preprocessing/` berisi 4 file CSV
- [ ] `modelling.py` berjalan sukses
- [ ] `screenshoot_dashboard.jpg` menunjukkan MLflow UI (localhost)
- [ ] `screenshoot_artifak.jpg` menunjukkan artefak model
- [ ] Kedua GitHub repo bersifat **PUBLIC**
- [ ] `Eksperimen_SML_Muhammad-Ikhlasul-Amal-Akbar.txt` berisi link repo yang benar
- [ ] `Workflow-CI.txt` berisi link repo yang benar
- [ ] GitHub Actions di Workflow-CI berhasil (centang hijau ✅)
- [ ] Bukti serving ada di `1.bukti_serving/`
- [ ] Minimal 3 screenshot Prometheus di `4.bukti monitoring Prometheus/`
- [ ] Minimal 3 screenshot Grafana di `5.bukti monitoring Grafana/` (dashboard bernama `mikhlasulamala`)
- [ ] Tidak ada ZIP dalam ZIP
