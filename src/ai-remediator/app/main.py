from fastapi import FastAPI, Request, BackgroundTasks, Header, HTTPException
import logging
import os
from app.services.policy_engine import PolicyEngine
from app.services.llm_analyzer import LLMAnalyzer

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("ai-remediator")

app = FastAPI(title="AI Remediator")

policy = PolicyEngine()
llm = LLMAnalyzer(
    base_url=os.getenv("OLLAMA_BASE_URL", "http://ollama:11434"),
    model=os.getenv("OLLAMA_MODEL", "llama3.2:1b")
)

@app.get("/health")
def health():
    return {"status": "ok"}

async def process_alert(alert: dict):
    alert_name = alert.get("labels", {}).get("alertname", "unknown")
    description = alert.get("annotations", {}).get("description", "")
    target = alert.get("labels", {}).get("service", "demo-app")

    logger.info(f"Processing alert: {alert_name} for target: {target}")
    
    logger.info("Asking LLM for remediation...")
    llm_result = await llm.analyze(alert_name, description)
    action_str = llm_result.get("action", "restart_pod")
    llm_reason = llm_result.get("reason", "")
    logger.info(f"LLM suggested: {action_str} (Reason: {llm_reason})")

    decision = policy.evaluate(action_str, target)
    if not decision.allowed:
        logger.warning(f"Policy denied action: {decision.reason}")
        return

    logger.info(f"Policy approved: {decision.action}")
    
    execution_mode = os.getenv("EXECUTION_MODE", "dry_run")
    if execution_mode == "dry_run":
        logger.info(f"[DRY-RUN] Would execute {decision.action} on {target}")
    else:
        logger.info(f"[LIVE] Executing {decision.action} on {target}")

@app.post("/webhook/alertmanager")
async def receive_alert(
    request: Request, 
    background_tasks: BackgroundTasks, 
    x_api_key: str = Header(None)
):
  #  expected_token = os.getenv("WEBHOOK_TOKEN", "super-secret-token")
  #  if x_api_key != expected_token:
  #      logger.warning(f"Unauthorized webhook attempt with token: {x_api_key}")
  #      raise HTTPException(status_code=403, detail="Invalid API Key")

    payload = await request.json()
    logger.info("Received alert from Alertmanager")
    
    if "alerts" in payload:
        for alert in payload["alerts"]:
            if alert.get("status") == "firing":
                background_tasks.add_task(process_alert, alert)
                
    return {"status": "received"}
