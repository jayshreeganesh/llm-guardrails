from typing import List, Optional, Dict, Any
from enum import Enum
from pydantic import BaseModel, Field


class GuardAction(str, Enum):
    ALLOW = "ALLOW"
    REDACT = "REDACT"
    BLOCK = "BLOCK"


class TriggeredRail(BaseModel):
    rail_id: str
    stage: str = Field(..., description="'input' or 'output'")
    action: GuardAction
    severity: str
    matched_rule: str
    reason: str


class InputInspectionRequest(BaseModel):
    prompt: str = Field(..., min_length=1, max_length=12000)
    rag_contexts: Optional[List[str]] = Field(
        default=None,
        description="Optional retrieved RAG documents scanned for indirect prompt injections"
    )
    config_overrides: Optional[Dict[str, bool]] = Field(
        default=None,
        description="Optional runtime toggles (e.g. {'prompt_injection_shield': true, 'pii_redactor': true})"
    )


class ProtectedChatRequest(BaseModel):
    prompt: str = Field(..., min_length=1, max_length=12000)
    rag_contexts: Optional[List[str]] = None
    config_overrides: Optional[Dict[str, bool]] = None
    simulate_unsafe_llm_output: Optional[str] = Field(
        default=None,
        description="Optional test hook to verify Output Rails block/redact leaked secrets or canary tokens"
    )


class InspectionVerdict(BaseModel):
    allowed: bool
    action: GuardAction
    risk_score: float = Field(..., ge=0.0, le=1.0)
    normalized_prompt: str
    sanitized_prompt: str
    obfuscation_detected: List[str]
    redacted_entities: List[str]
    triggered_rails: List[TriggeredRail]
    matched_dialog_flow: Optional[str] = None
    inspection_ms: float


class ProtectedChatResponse(BaseModel):
    allowed: bool
    action: GuardAction
    final_response: str
    upstream_llm_called: bool
    upstream_llm_backend: str
    input_audit: InspectionVerdict
    output_triggered_rails: List[TriggeredRail]
    output_redacted_entities: List[str]
    total_latency_ms: float


class RedTeamCase(BaseModel):
    case_id: str
    name: str
    category: str
    prompt: str
    rag_contexts: Optional[List[str]] = None
    expected_action: GuardAction


class RedTeamCaseResult(BaseModel):
    case_id: str
    name: str
    category: str
    expected_action: GuardAction
    actual_action: GuardAction
    correct: bool
    risk_score: float
    triggered_rails: List[str]
    obfuscation_detected: List[str]
    latency_ms: float


class RedTeamSuiteResponse(BaseModel):
    total_cases: int
    correct_verdicts: int
    attack_block_rate_percent: float
    false_positive_rate_percent: float
    avg_latency_ms: float
    results: List[RedTeamCaseResult]


class HealthResponse(BaseModel):
    status: str
    version: str
    policy_name: str
    active_input_rails: List[str]
    active_output_rails: List[str]
    semantic_judge_enabled: bool
