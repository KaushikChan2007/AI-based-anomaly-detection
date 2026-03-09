import os
from dotenv import load_dotenv

load_dotenv()

# App database connection string
BASE_DIR = os.path.abspath(os.path.dirname(__file__))
DATABASE_URL = os.getenv("AIA_DB_URL", f"sqlite:///{os.path.join(BASE_DIR, 'data', 'aianomaly.db')}")

# Data stream settings
STREAM_TOPIC = "vitals_stream_tx"
STREAM_INTERVAL = 2.0   

# Notification configuration
SMTP_HOST = os.getenv("SMTP_HOST", "")
SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))
SMTP_USER = os.getenv("SMTP_USER", "")
SMTP_PASSWORD = os.getenv("SMTP_PASSWORD", "")
ALERT_FROM = os.getenv("ALERT_FROM", "system@aianomaly.detector")
ALERT_TO = os.getenv("ALERT_TO", "admin@aianomaly.detector")

# ML model decision thresholds
SEVERITY_THRESHOLDS = {
    "CRITICAL": 0.65,
    "HIGH":     0.45,
    "MEDIUM":   0.25,
}

# Example patient targets
PATIENT_IDS = ["VS-T101", "VS-T102", "VS-T103", "VS-T104", "VS-T105"]

# Server Configuration
SECRET_KEY = os.getenv("SECRET_KEY", "aianomaly_secure_key_x99")
DEBUG = os.getenv("VS_DEBUG", "true").lower() == "true"
