# AI Self-Healing Observability Pipeline

An AI-powered DevOps pipeline that detects infrastructure anomalies, analyzes them using a local LLM, and automatically suggests remediation actions through a strict Policy Engine.

## 🏗 Architecture

The pipeline consists of the following components:

- **Demo App:** FastAPI application that simulates faults.
- **Prometheus:** Collects metrics and triggers alerts.
- **Alertmanager:** Routes alerts to the AI Remediator.
- **AI Remediator:** Uses Ollama (LLM) to analyze alerts, checks the Policy Engine, and logs the suggested action.
- **Grafana & Loki:** Visualizes metrics and logs.
- **Chaos Monkey:** Automatically triggers faults every 2 minutes.

## 🛠 Tech Stack

*   **Observability:** Prometheus, Grafana, Loki, Promtail
*   **AI/LLM:** Ollama (llama3.2:1b)
*   **Backend:** Python (FastAPI)
*   **Infrastructure:** Docker Compose
*   **Chaos Engineering:** Custom Chaos Monkey script
# AI Self-Healing Observability Pipeline

An AI-powered DevOps pipeline that detects infrastructure anomalies, analyzes them using a local LLM, and automatically suggests remediation actions through a strict Policy Engine.

## 🏗 Architecture

The pipeline consists of the following components:

- **Demo App:** FastAPI application that simulates faults.
- **Prometheus:** Collects metrics and triggers alerts.
- **Alertmanager:** Routes alerts to the AI Remediator.
- **AI Remediator:** Uses Ollama (LLM) to analyze alerts, checks the Policy Engine, and logs the suggested action.
- **Grafana & Loki:** Visualizes metrics and logs.
- **Chaos Monkey:** Automatically triggers faults every 2 minutes.

## 🛠 Tech Stack

*   **Observability:** Prometheus, Grafana, Loki, Promtail
*   **AI/LLM:** Ollama (llama3.2:1b)
*   **Backend:** Python (FastAPI)
*   **Infrastructure:** Docker Compose
*   **Chaos Engineering:** Custom Chaos Monkey script
