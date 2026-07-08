# 🌿 BIOKAYA
### Sistem Biodigester Cerdas Berbasis IoT Antares-LoRaWAN
*untuk Optimalisasi Produksi Biogas dan Pupuk Organik di Peternakan Ayam*

---

## Tampilan Aplikasi

![Dashboard BIOKAYA](assets/dashboard_screenshot.png)

---

## Desain Hardware — Kotak Panel IoT

![Desain Hardware BIOKAYA](assets/hardware_design.png)

---

## Tentang BIOKAYA

**BIOKAYA** adalah aplikasi web berbasis IoT yang dirancang untuk memantau kinerja biodigester pada peternakan ayam secara real-time. Sistem mengintegrasikan sensor lapangan, komunikasi LoRaWAN, platform Antares, basis data, dashboard monitoring, dan modul rekomendasi operasional.

| Informasi | Detail |
|---|---|
| **Pencipta** | Dinda Natasya |
| **Institusi** | Telkom University Purwokerto |
| **Versi** | 1.0 |
| **Bahasa Pemrograman** | Python, JavaScript, HTML, CSS |
| **Framework** | Flask |
| **Platform IoT** | Antares-LoRaWAN |

---

## Fitur Utama

- 📡 **Monitoring Real-Time** — Suhu, pH, tekanan gas, volume biogas, kelembapan, level substrat
- 🔔 **Peringatan Dini** — Klasifikasi status AMAN / WASPADA / KRITIS otomatis
- ⚗️ **Pencatatan Produksi** — Input kotoran ayam, biogas, digestate, pupuk organik
- 📋 **Laporan Otomatis** — Harian, mingguan, bulanan
- 🔗 **Integrasi Antares** — Tarik data sensor langsung dari platform IoT Antares

---

## Struktur Proyek

```
biokaya/
├── app.py                  # Entry point aplikasi Flask
├── config.py               # Konfigurasi & ambang batas
├── requirements.txt        # Dependensi Python
├── modules/
│   ├── auth.py             # Autentikasi & kontrol akses
│   ├── antares_client.py   # Klien API Antares IoT
│   ├── sensor_service.py   # Layanan data sensor
│   ├── alert_engine.py     # Mesin peringatan dini
│   ├── production_service.py # Layanan produksi biogas
│   └── report_service.py   # Generator laporan
├── models/
│   ├── user.py             # Model pengguna
│   └── digester.py         # Model farm, digester, device, sensor, alert, produksi
├── templates/
│   ├── login.html          # Halaman login
│   ├── dashboard.html      # Dashboard utama
│   ├── sensor_monitoring.html # Monitoring sensor & grafik
│   ├── production.html     # Input & ringkasan produksi
│   ├── alerts.html         # Manajemen alert & tindakan korektif
│   └── reports.html        # Laporan operasional
└── static/
    ├── css/style.css       # Stylesheet utama
    └── js/
        ├── dashboard.js    # Logika dashboard
        └── chart_sensor.js # Fungsi visualisasi grafik
```

---

## Cara Menjalankan

### 1. Clone repository
```bash
git clone https://github.com/USERNAME/biokaya.git
cd biokaya
```

### 2. Install dependensi
```bash
pip install -r requirements.txt
```

### 3. Konfigurasi Antares (opsional)
Edit `config.py` dan isi:
```python
ANTARES_ACCESS_KEY  = "YOUR_ANTARES_ACCESS_KEY"
ANTARES_APP_NAME    = "NAMA_APLIKASI_ANTARES"
ANTARES_DEVICE_NAME = "NAMA_DEVICE_ANTARES"
```

### 4. Jalankan aplikasi
```bash
python app.py
```

### 5. Buka di browser
```
http://localhost:5000
```

**Akun demo:**
| Username | Password | Role |
|---|---|---|
| admin | admin123 | Administrator |
| operator | operator123 | Operator |
| peneliti | peneliti123 | Peneliti |

---

## Arsitektur Sistem

```
[Sensor Lapangan] → [Node LoRa/ESP32] → [Gateway LoRaWAN]
                                              ↓
                                    [Platform Antares IoT]
                                              ↓
                              [Server Aplikasi BIOKAYA (Flask)]
                                              ↓
                              [Dashboard Web → Operator/Admin]
```

---

## Parameter yang Dipantau

| Parameter | Satuan | Rentang Normal |
|---|---|---|
| Suhu Digester | °C | 25 – 40 |
| pH Substrat | skala pH | 6.5 – 7.5 |
| Tekanan Gas | kPa | < 2.0 |
| Volume Gas | Liter | sesuai kapasitas |
| Kelembapan | % | < 90 |
| Level Substrat | % | sesuai kapasitas |

---

## Hak Cipta

© 2024 **Dinda Natasya** — Telkom University Purwokerto.
Program komputer ini dilindungi oleh Hak Cipta sesuai ketentuan yang berlaku.
