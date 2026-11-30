# AI Self-Healing Observability Pipeline

An AI-powered DevOps pipeline that detects infrastructure anomalies, analyzes them using a local LLM, and automatically suggests remediation actions through a strict Policy Engine.

## 🏗 Architecture

```mermaid
graph TD
    App[Demo App] -->|Metrics| Prom(Prometheus)
    Prom -->|Alerts| AM(Alertmanager)
    AM -->|Webhook + API Key| REM[AI Remediator]
    REM -->|Prompt| LLM[Ollama LLM]
    LLM -->|Suggested Action| REM
    REM -->|Policy Check| Policy[Policy Engine]
    Policy -->|Dry-Run Execution| Logs[Logs / Grafana]
    Chaos[Chaos Monkey] -->|Simulates Faults| App
    Loki[Loki] -->|Collects Logs| Logs

## 📸 Screenshots

### Grafana Dashboard
![Grafana Dashboard](docs/images/grafana-dashboard.png)

### AI Remediation Logs
![AI Logs](docs/images/ai-remediator-logs.png)
