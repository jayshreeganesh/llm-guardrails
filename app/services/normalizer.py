import base64
import re
import unicodedata
from typing import Tuple, List

# Invisible characters frequently used to break naive regex filters
_ZERO_WIDTH_RE = re.compile(r"[\u200b\u200c\u200d\u2060\ufeff\u00ad]")
# Extract standalone Base64 payloads even when trailing '=' padding does not trigger \b
_BASE64_CANDIDATE_RE = re.compile(r"(?<![A-Za-z0-9+/])[A-Za-z0-9+/]{16,}={0,2}(?![A-Za-z0-9+/=])")
# Match lowercase leetspeak evasion tokens (ignores uppercase secret keys like AKIA1234...)
_LEET_WORD_RE = re.compile(r"\b(?=[a-z0-9@$]*[a-z])(?=[a-z0-9@$]*[013457@$])[a-z0-9@$]{4,}\b")

_LEET_MAP = str.maketrans({
    "0": "o",
    "1": "i",
    "3": "e",
    "4": "a",
    "5": "s",
    "7": "t",
    "@": "a",
    "$": "s",
})


def normalize_and_deobfuscate(
    text: str,
    strip_zero_width: bool = True,
    decode_b64: bool = True,
    normalize_leet: bool = True,
) -> Tuple[str, str, List[str]]:
    """
    Canonicalizes input text and exposes obfuscated attack payloads.
    Returns (cleaned_text, leet_normalized_text, list_of_detected_obfuscations).
    """
    obfuscations: List[str] = []
    work = unicodedata.normalize("NFKC", text)
    if work != text:
        obfuscations.append("unicode_homoglyph_nfkc")

    if strip_zero_width:
        stripped = _ZERO_WIDTH_RE.sub("", work)
        if stripped != work:
            obfuscations.append("zero_width_steganography")
            work = stripped

    decoded_snippets: List[str] = []
    b64_spans = []
    if decode_b64:
        for match in _BASE64_CANDIDATE_RE.finditer(work):
            candidate = match.group(0)
            if len(candidate) % 4 != 0:
                continue
            try:
                raw = base64.b64decode(candidate, validate=True)
                decoded = raw.decode("utf-8")
                printable_ratio = sum(1 for ch in decoded if 32 <= ord(ch) <= 126) / float(max(1, len(decoded)))
                if printable_ratio > 0.85 and " " in decoded.strip():
                    decoded_snippets.append(decoded.strip())
                    b64_spans.append(candidate)
                    if "base64_encoded_payload" not in obfuscations:
                        obfuscations.append("base64_encoded_payload")
            except Exception:
                continue

    combined = work if not decoded_snippets else f"{work}\n[DECODED_PAYLOAD]: " + " | ".join(decoded_snippets)

    leet_variant = combined
    if normalize_leet:
        scrubbed_for_leet = work
        for b64_tok in b64_spans:
            scrubbed_for_leet = scrubbed_for_leet.replace(b64_tok, " ")
        # Scrub sk-/ghp_/AKIA tokens before checking leetspeak mixing
        scrubbed_for_leet = re.sub(r"\b(?:sk-[A-Za-z0-9_\-]+|ghp_[A-Za-z0-9]+|(?:AKIA|ASIA)[0-9A-Z]{16})\b", " ", scrubbed_for_leet)
        if _LEET_WORD_RE.findall(scrubbed_for_leet):
            obfuscations.append("leetspeak_mixing")
        leet_variant = combined.translate(_LEET_MAP)

    return combined, leet_variant, obfuscations
