# AI Anomaly Detector

## Overview
AI Anomaly Detector is an advanced, real-time monitoring and anomaly detection platform designed for continuous data streams. It features a robust Python/Flask backend with machine learning integration and a responsive, dark-mode dashboard for live visualization of stream metrics.

## Project Structure
- `backend/`: Python API server, stream producers/consumers, data storage, and anomaly detection models.
- `frontend/`: Web-based dashboard built with HTML, CSS, and modern JavaScript.

## Getting Started

### Backend Setup
1. Navigate to the `backend` directory:
   ```bash
   cd backend
   ```
2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   # On Windows:
   .\venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Start the server (which also spins up the data stream and consumers):
   ```bash
   python app.py
   ```

### Frontend Setup
1. Open `frontend/index.html` in your web browser. The dashboard will automatically connect to the backend API via WebSockets.

## Key Features
- **Live Stream Monitoring**: Immediate visualization of incoming data packets.
- **Intelligent Anomaly Detection**: Driven by ML algorithms to catch significant derivations in real-time.
- **Alerting System**: Automated severity classification (LOW, MEDIUM, HIGH, CRITICAL) for detected anomalies.
