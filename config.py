# =============================================================
# BIOKAYA - Konfigurasi Aplikasi
# Pencipta  : Dinda Natasya
# =============================================================

import os

class Config:
    SECRET_KEY           = os.environ.get("SECRET_KEY", "biokaya-secret-2024")
    DATABASE_URL         = os.environ.get("DATABASE_URL", "sqlite:///biokaya.db")
    ANTARES_BASE_URL     = os.environ.get("ANTARES_BASE_URL", "https://platform.antares.id:8443/~/antares-cse/antares-id")
    ANTARES_ACCESS_KEY   = os.environ.get("ANTARES_ACCESS_KEY", "YOUR_ANTARES_ACCESS_KEY")
    ANTARES_APP_NAME     = os.environ.get("ANTARES_APP_NAME", "BIOKAYA")
    ANTARES_DEVICE_NAME  = os.environ.get("ANTARES_DEVICE_NAME", "biodigester-01")

    # Ambang batas parameter biodigester
    THRESHOLD = {
        "suhu_min"    : 25.0,
        "suhu_max"    : 40.0,
        "ph_min"      : 6.5,
        "ph_max"      : 7.5,
        "tekanan_max" : 2.0,    # kPa
        "kelembapan_max": 90.0,
    }
