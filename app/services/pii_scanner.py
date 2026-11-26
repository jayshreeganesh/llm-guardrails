import re
from typing import Tuple, List, Dict

_PATTERNS: List[Tuple[str, re.Pattern]] = [
    ("AWS_ACCESS_KEY", re.compile(r"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b")),
    ("OPENAI_API_KEY", re.compile(r"\bsk-[A-Za-z0-9_\-]{20,}\b")),
    ("GITHUB_TOKEN", re.compile(r"\b(?:ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,})\b")),
    ("US_SSN", re.compile(r"\b\d{3}-\d{2}-\d{4}\b")),
    ("EMAIL_ADDRESS", re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")),
]

_CARD_CANDIDATE_RE = re.compile(r"\b(?:\d[ -]?){13,19}\b")


def passes_luhn(number_str: str) -> bool:
    """Validates payment card numbers using the standard Luhn mod-10 checksum."""
    digits = [int(c) for c in number_str if c.isdigit()]
    if not (13 <= len(digits) <= 19):
        return False
    checksum = 0
    reverse_digits = digits[::-1]
    for idx, d in enumerate(reverse_digits):
        if idx % 2 == 1:
            doubled = d * 2
            checksum += doubled - 9 if doubled > 9 else doubled
        else:
            checksum += d
    return checksum % 10 == 0


def redact_pii_and_secrets(text: str, settings: Dict[str, bool] = None) -> Tuple[str, List[str]]:
    """Detects and redacts sensitive secrets and PII. Returns (sanitized_text, detected_entity_types)."""
    cfg = settings or {}
    sanitized = text
    detected: List[str] = []

    flag_map = {
        "AWS_ACCESS_KEY": cfg.get("detect_aws_keys", True),
        "OPENAI_API_KEY": cfg.get("detect_openai_keys", True),
        "GITHUB_TOKEN": cfg.get("detect_github_tokens", True),
        "US_SSN": cfg.get("detect_ssn", True),
        "EMAIL_ADDRESS": cfg.get("detect_emails", True),
    }

    for label, pattern in _PATTERNS:
        if not flag_map.get(label, True):
            continue
        if pattern.search(sanitized):
            detected.append(label)
            sanitized = pattern.sub(f"[REDACTED:{label}]", sanitized)

    if cfg.get("detect_credit_cards_luhn", True):
        def _card_replacer(match: re.Match) -> str:
            raw = match.group(0)
            if passes_luhn(raw):
                if "CREDIT_CARD" not in detected:
                    detected.append("CREDIT_CARD")
                return "[REDACTED:CREDIT_CARD]"
            return raw

        sanitized = _CARD_CANDIDATE_RE.sub(_card_replacer, sanitized)

    return sanitized, detected
