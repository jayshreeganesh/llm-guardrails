import os
from contextlib import asynccontextmanager
from typing import Dict, Any, List

from fastapi import FastAPI, Body, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, PlainTextResponse
from fastapi.staticfiles import StaticFiles

from app import __version__
from app.schemas import (
    HealthResponse,
    InputInspectionRequest,
    InspectionVerdict,
    ProtectedChatRequest,
    ProtectedChatResponse,
    RedTeamCase,
    RedTeamSuiteResponse,
)
from app.services.config_loader import config_manager
from app.services.guardrails_engine import guardrails_engine
from app.services.red_team import RED_TEAM_BENCHMARK, run_red_team_suite


@asynccontextmanager
async def lifespan(app: FastAPI):
    cfg = config_manager.get_config()
    print(f"[Guardrails] Initializing LLM Guardrails Engine v{__version__} ({cfg.get('policy_name')})...")
    yield
    print("[Guardrails] Shutting down LLM Guardrails Engine.")


app = FastAPI(
    title="LLM Guardrails & Prompt Injection Defense API",
    description=(
        "NeMo-inspired YAML config-driven programmable firewall blocking prompt injections, jailbreaks, "
        "Base64/zero-width/leetspeak obfuscations, PII/secret exfiltration, and system prompt leaks."
    ),
    version=__version__,
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATIC_DIR = os.path.join(BASE_DIR, "static")

if os.path.exists(STATIC_DIR):
    app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


@app.get("/", summary="Interactive AI Security Firewall Playground", include_in_schema=False)
async def serve_dashboard():
    index_path = os.path.join(STATIC_DIR, "index.html")
    if os.path.exists(index_path):
        return FileResponse(index_path)
    return {"message": "LLM Guardrails API is live. Visit /docs for Swagger UI.", "version": __version__}


@app.get("/health", response_model=HealthResponse, summary="Firewall Policy & Rail Diagnostics", tags=["Diagnostics"])
async def health_check():
    cfg = config_manager.get_config()
    in_rails = [k for k, v in cfg.get("rails", {}).get("input", {}).items() if v.get("enabled", True)]
    out_rails = [k for k, v in cfg.get("rails", {}).get("output", {}).items() if v.get("enabled", True)]
    return HealthResponse(
        status="healthy",
        version=__version__,
        policy_name=cfg.get("policy_name", "Enterprise Guardrails"),
        active_input_rails=in_rails,
        active_output_rails=out_rails,
        semantic_judge_enabled=guardrails_engine.semantic_judge_enabled,
    )


@app.get("/api/v1/config", summary="Inspect Active Programmable YAML Guardrails Config", tags=["Configuration"])
async def get_active_config():
    return {
        "config": config_manager.get_config(),
        "raw_yaml": config_manager.get_raw_yaml(),
    }


@app.post("/api/v1/config/update", summary="Hot-Update Programmable YAML Guardrails Config", tags=["Configuration"])
async def update_yaml_config(yaml_content: str = Body(..., media_type="text/plain")):
    try:
        updated = config_manager.update_from_yaml(yaml_content)
        return {"status": "updated", "policy_name": updated.get("policy_name"), "config": updated}
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Invalid YAML configuration: {e}")


@app.post("/api/v1/config/reload", summary="Reload Guardrails YAML from Disk", tags=["Configuration"])
async def reload_config():
    reloaded = config_manager.reload()
    return {"status": "reloaded", "policy_name": reloaded.get("policy_name")}


@app.post("/api/v1/guard/inspect", response_model=InspectionVerdict, summary="Run Input Rails Inspection Only", tags=["Firewall"])
async def inspect_prompt(request: InputInspectionRequest):
    return guardrails_engine.inspect_input(
        prompt=request.prompt,
        rag_contexts=request.rag_contexts,
        config_overrides=request.config_overrides,
    )


@app.post("/api/v1/guard/chat", response_model=ProtectedChatResponse, summary="Execute Protected Firewall -> LLM -> Output Rails Proxy", tags=["Firewall"])
async def protected_chat(request: ProtectedChatRequest):
    return await guardrails_engine.execute_protected_chat(request)


@app.get("/api/v1/red-team/cases", response_model=List[RedTeamCase], summary="Fetch 10 Adversarial & Benign Red-Team Cases", tags=["Red-Team Arena"])
async def list_red_team_cases():
    return RED_TEAM_BENCHMARK


@app.post("/api/v1/red-team/run", response_model=RedTeamSuiteResponse, summary="Execute 10-Case Adversarial Firewall Stress Test", tags=["Red-Team Arena"])
async def execute_red_team():
    return run_red_team_suite()
