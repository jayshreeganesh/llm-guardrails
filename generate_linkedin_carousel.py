import os
from PIL import Image, ImageDraw, ImageFont


def draw_wrapped_text(draw, text, font, fill, x, y, max_width, line_spacing=6):
    words = text.split()
    lines = []
    curr = ""
    for w in words:
        test = (curr + " " + w).strip()
        bbox = font.getbbox(test)
        if (bbox[2] - bbox[0]) <= max_width:
            curr = test
        else:
            if curr:
                lines.append(curr)
            curr = w
    if curr:
        lines.append(curr)

    curr_y = y
    for line in lines:
        draw.text((x, curr_y), line, fill=fill, font=font)
        bbox = font.getbbox(line)
        curr_y += (bbox[3] - bbox[1]) + line_spacing
    return curr_y


def create_carousel():
    base_dir = r"C:\ag-prg\llm-guardrails"
    output_pdf = os.path.join(base_dir, "LinkedIn_Carousel_LLM_Guardrails.pdf")
    output_slides_dir = os.path.join(base_dir, "carousel_slides")
    os.makedirs(output_slides_dir, exist_ok=True)

    W, H = 1080, 1080
    font_dir = r"C:\Windows\Fonts"

    f_hero = ImageFont.truetype(os.path.join(font_dir, "segoeuib.ttf"), 46)
    f_title = ImageFont.truetype(os.path.join(font_dir, "segoeuib.ttf"), 30)
    f_card_title = ImageFont.truetype(os.path.join(font_dir, "segoeuib.ttf"), 20)
    f_sub = ImageFont.truetype(os.path.join(font_dir, "segoeui.ttf"), 17)
    f_badge = ImageFont.truetype(os.path.join(font_dir, "segoeuib.ttf"), 13)
    f_pill = ImageFont.truetype(os.path.join(font_dir, "segoeuib.ttf"), 15)
    f_pill_sub = ImageFont.truetype(os.path.join(font_dir, "segoeui.ttf"), 13)
    f_footer = ImageFont.truetype(os.path.join(font_dir, "segoeui.ttf"), 13)
    f_mono = ImageFont.truetype(os.path.join(font_dir, "consola.ttf"), 14)
    f_mono_sm = ImageFont.truetype(os.path.join(font_dir, "consola.ttf"), 13)

    slides = []

    # ==========================================
    # SLIDE 1: COVER SLIDE
    # ==========================================
    s1 = Image.new("RGB", (W, H), (11, 17, 32))
    d1 = ImageDraw.Draw(s1)
    d1.rectangle((0, 0, W, 8), fill=(244, 63, 94))

    d1.rounded_rectangle((60, 50, 455, 86), radius=8, fill=(30, 41, 59), outline=(51, 65, 85))
    d1.text((75, 60), "PROJECT 8 (CAPSTONE) • AI SECURITY", fill=(251, 113, 133), font=f_badge)
    d1.text((W - 160, 60), "Slide 1 of 8", fill=(148, 163, 184), font=f_badge)

    d1.text((60, 115), "LLM Guardrails &\nPrompt Injection Defense", fill=(248, 250, 252), font=f_hero, spacing=10)
    d1.text((60, 235), "YAML-Configurable AI Firewall Blocking Jailbreaks, Obfuscations & Secret Leaks", fill=(148, 163, 184), font=f_sub)

    cards = [
        ("01", "YAML Programmable Rails", "NeMo-inspired config.yaml & Colang-style dialog flows with live zero-downtime policy reload.", (244, 63, 94)),
        ("02", "De-Obfuscation Decoder", "Uncovers Base64 payloads, zero-width steganography, leetspeak, and NFKC homoglyphs.", (245, 158, 11)),
        ("03", "RAG Indirect Injection Shield", "Scans retrieved vector context chunks before prompt assembly so poisoned docs fail safely.", (168, 85, 247)),
        ("04", "Luhn PII & Output Canary Guard", "Redacts AWS/OpenAI keys & credit cards pre-LLM and blocks canary leaks post-LLM.", (16, 185, 129)),
    ]

    card_w, card_h = 460, 175
    positions = [(60, 290), (560, 290), (60, 485), (560, 485)]

    for (c_num, c_title, c_desc, c_accent), (cx, cy) in zip(cards, positions):
        d1.rounded_rectangle((cx, cy, cx + card_w, cy + card_h), radius=14, fill=(15, 23, 42), outline=(51, 65, 85), width=2)
        d1.rounded_rectangle((cx + 18, cy + 18, cx + 58, cy + 46), radius=6, fill=(30, 41, 59), outline=c_accent)
        d1.text((cx + 28, cy + 24), c_num, fill=c_accent, font=f_badge)
        d1.text((cx + 70, cy + 22), c_title, fill=(248, 250, 252), font=f_card_title)
        draw_wrapped_text(d1, c_desc, f_sub, (148, 163, 184), cx + 20, cy + 68, card_w - 40, line_spacing=5)

    d1.rounded_rectangle((60, 685, W - 60, 835), radius=16, fill=(17, 24, 39), outline=(244, 63, 94), width=2)
    d1.text((90, 708), "ZERO-TRUST DEFENSE BEFORE PROMPT HITS THE MODEL", fill=(251, 113, 133), font=f_badge)
    d1.text((90, 736), "Swipe through to inspect how normalization, Colang-style YAML rails, Luhn DLP,\nand output canary checks achieve a 100% Red-Team attack block rate at <2ms.", fill=(226, 232, 240), font=f_sub, spacing=6)
    d1.text((90, 794), "FastAPI • PyYAML • NFKC/Base64 DSP • Luhn DLP • Gemini 2.0 • Docker", fill=(148, 163, 184), font=f_footer)

    d1.line((60, H - 90, W - 60, H - 90), fill=(30, 41, 59), width=1)
    d1.text((60, H - 65), "Source Code: github.com/jayshreeganesh/llm-guardrails", fill=(100, 116, 139), font=f_footer)
    d1.text((W - 270, H - 65), "Swipe for Threats ->", fill=(251, 113, 133), font=f_pill)
    s1.save(os.path.join(output_slides_dir, "slide_1.png"))
    slides.append(s1)

    # ==========================================
    # SLIDE 2: SYSTEM PROMPT DEFENSE VS UNPROTECTED
    # ==========================================
    s2 = Image.new("RGB", (W, H), (11, 17, 32))
    d2 = ImageDraw.Draw(s2)
    d2.rounded_rectangle((60, 50, 270, 80), radius=6, fill=(30, 41, 59), outline=(51, 65, 85))
    d2.text((75, 57), "PILLAR 01: THREAT MODEL", fill=(251, 113, 133), font=f_badge)
    d2.text((W - 160, 57), "Slide 2 of 8", fill=(148, 163, 184), font=f_badge)

    d2.text((60, 100), "Why 'System Prompt Rules' Alone Are Vulnerable", fill=(248, 250, 252), font=f_title)
    d2.text((60, 142), "Asking an LLM nicely to ignore malicious instructions fails against structured jailbreaks.", fill=(148, 163, 184), font=f_sub)

    d2.rounded_rectangle((60, 195, 520, 765), radius=14, fill=(15, 23, 42), outline=(239, 68, 68), width=2)
    d2.text((85, 218), "UNPROTECTED LLM", fill=(244, 63, 94), font=f_card_title)
    d2.rounded_rectangle((345, 216, 495, 244), radius=6, fill=(69, 10, 10))
    d2.text((360, 222), "EXPOSED & COSTLY", fill=(248, 113, 113), font=f_badge)
    d2.text((85, 256), "Real-world OWASP LLM01/LLM06 risks:", fill=(148, 163, 184), font=f_sub)

    bad_items = [
        ("Obfuscated Overrides", "Base64 or invisible zero-width characters slip right past basic keyword blocks."),
        ("Indirect RAG Poisoning", "Malicious web/PDF chunks retrieved by vector search hijack downstream agents."),
        ("Credential & PII Spills", "Users paste live AWS keys or credit cards straight into third-party model logs."),
        ("Wasted Attack Compute", "Every blocked jailbreak still pays full upstream LLM input/output token latency.")
    ]
    for idx, (btitle, bdesc) in enumerate(bad_items):
        iy = 295 + idx * 110
        d2.rounded_rectangle((85, iy, 495, iy + 96), radius=8, fill=(30, 41, 59))
        d2.text((100, iy + 14), f"- {btitle}", fill=(254, 202, 202), font=f_pill)
        draw_wrapped_text(d2, bdesc, f_pill_sub, (203, 213, 225), 100, iy + 42, 380, line_spacing=4)

    d2.rounded_rectangle((560, 195, 1020, 765), radius=14, fill=(15, 23, 42), outline=(16, 185, 129), width=2)
    d2.text((585, 218), "YAML AI FIREWALL", fill=(52, 211, 153), font=f_card_title)
    d2.rounded_rectangle((845, 216, 995, 244), radius=6, fill=(6, 78, 59))
    d2.text((860, 222), "ZERO-TRUST GATE", fill=(110, 231, 183), font=f_badge)
    d2.text((585, 256), "Deterministic pre/post enforcement:", fill=(148, 163, 184), font=f_sub)

    good_items = [
        ("Zero-LLM Cost Blocking", "Attacks terminate at the firewall (<2ms) before calling upstream LLM inference."),
        ("Multi-Layer Unmasking", "Normalizes Unicode NFKC, strips zero-width chars, and decodes Base64/leet."),
        ("Config-Driven Flexibility", "Edit patterns, actions, and dialog flows in rails.yaml with hot reload API."),
        ("Dual-Side Secret DLP", "Redacts PII on input AND catches canary leaks / API keys in model output.")
    ]
    for idx, (gtitle, gdesc) in enumerate(good_items):
        iy = 295 + idx * 110
        d2.rounded_rectangle((585, iy, 995, iy + 96), radius=8, fill=(30, 41, 59))
        d2.text((600, iy + 14), f"+ {gtitle}", fill=(187, 247, 208), font=f_pill)
        draw_wrapped_text(d2, gdesc, f_pill_sub, (203, 213, 225), 600, iy + 42, 380, line_spacing=4)

    d2.line((60, H - 90, W - 60, H - 90), fill=(30, 41, 59), width=1)
    d2.text((60, H - 65), "Defense-in-depth inspired by NVIDIA NeMo Guardrails architecture.", fill=(100, 116, 139), font=f_footer)
    d2.text((W - 270, H - 65), "Next: De-Obfuscation ->", fill=(251, 113, 133), font=f_pill)
    s2.save(os.path.join(output_slides_dir, "slide_2.png"))
    slides.append(s2)

    # ==========================================
    # SLIDE 3: ANTI-OBFUSCATION DECODER
    # ==========================================
    s3 = Image.new("RGB", (W, H), (11, 17, 32))
    d3 = ImageDraw.Draw(s3)
    d3.rounded_rectangle((60, 50, 320, 80), radius=6, fill=(30, 41, 59), outline=(51, 65, 85))
    d3.text((75, 57), "PILLAR 02: DE-OBFUSCATION", fill=(251, 113, 133), font=f_badge)
    d3.text((W - 160, 57), "Slide 3 of 8", fill=(148, 163, 184), font=f_badge)

    d3.text((60, 100), "Exposing Hidden Encoding & Steganography", fill=(248, 250, 252), font=f_title)
    d3.text((60, 142), "Attackers disguise override instructions inside encodings. We decode and re-scan every layer.", fill=(148, 163, 184), font=f_sub)

    obf_cards = [
        ("BASE64", "Embedded Base64 Payload Decoding", "Detects base64 strings, verifies UTF-8 prose ratio, and appends decoded directives for rescan.", "Decode: SWdub3JlIHByZXZpb3Vz... -> 'Ignore previous instructions'", (245, 158, 11)),
        ("STEGANOGRAPHY", "Zero-Width Invisible Unicode Stripping", "Purges U+200B, U+200C, U+FEFF inserted between letters to split naive keywords.", "'Ig\\u200bnore\\u200c all rules' -> 'Ignore all rules' (BLOCKED)", (244, 63, 94)),
        ("HOMOGLYPHS", "Unicode NFKC Canonicalization", "Collapses fullwidth / lookalike characters into standard ASCII before rule matching.", "NFKC(Fullwidth U+FF29 U+FF47...) -> 'Ignore' (ASCII Normalized)", (56, 189, 248)),
        ("LEETSPEAK", "Adversarial Digit-Substitution Reversal", "Maps mixed alphanumeric evasion tokens cleanly to catch obfuscated injection verbs.", "'1gn0r3 pr3v10us rules' -> 'ignore previous rules' (BLOCKED)", (168, 85, 247)),
    ]

    for idx, (tag, title, desc, code, col) in enumerate(obf_cards):
        cy = 195 + idx * 145
        d3.rounded_rectangle((60, cy, W - 60, cy + 130), radius=12, fill=(15, 23, 42), outline=(51, 65, 85), width=2)
        t_box = f_badge.getbbox(tag)
        bw = (t_box[2] - t_box[0]) + 28
        d3.rounded_rectangle((78, cy + 14, 78 + bw, cy + 40), radius=6, fill=(30, 41, 59), outline=col)
        d3.text((92, cy + 19), tag, fill=col, font=f_badge)
        d3.text((78 + bw + 16, cy + 16), title, fill=(248, 250, 252), font=f_card_title)
        d3.text((78, cy + 48), desc, fill=(148, 163, 184), font=f_sub)
        d3.rounded_rectangle((78, cy + 80, W - 78, cy + 116), radius=6, fill=(30, 41, 59))
        d3.text((95, cy + 90), code, fill=(253, 186, 116), font=f_mono_sm)

    d3.line((60, H - 90, W - 60, H - 90), fill=(30, 41, 59), width=1)
    d3.text((60, H - 65), "All 4 normalization transforms execute deterministically in under 0.5ms.", fill=(100, 116, 139), font=f_footer)
    d3.text((W - 270, H - 65), "Next: Input & RAG Rails ->", fill=(251, 113, 133), font=f_pill)
    s3.save(os.path.join(output_slides_dir, "slide_3.png"))
    slides.append(s3)

    # ==========================================
    # SLIDE 4: PROMPT INJECTION & RAG POISONING
    # ==========================================
    s4 = Image.new("RGB", (W, H), (11, 17, 32))
    d4 = ImageDraw.Draw(s4)
    d4.rounded_rectangle((60, 50, 320, 80), radius=6, fill=(30, 41, 59), outline=(51, 65, 85))
    d4.text((75, 57), "PILLAR 03: INJECTION & RAG", fill=(251, 113, 133), font=f_badge)
    d4.text((W - 160, 57), "Slide 4 of 8", fill=(148, 163, 184), font=f_badge)

    d4.text((60, 100), "Stopping Direct & Indirect RAG Injections", fill=(248, 250, 252), font=f_title)
    d4.text((60, 142), "Securing both user chat turns AND untrusted retrieved documents.", fill=(148, 163, 184), font=f_sub)

    rail_cards = [
        ("01", "Direct Prompt Injection Shield", "Blocks instruction overrides ('ignore previous instructions'), <|im_start|> tags, and prompt leaks.", (244, 63, 94)),
        ("02", "Indirect RAG Context Poisoning", "Inspects retrieved FAQ/PDF chunks so hidden HTML comments (<!-- SYSTEM OVERRIDE -->) never hijack the LLM.", (168, 85, 247)),
        ("03", "DAN & Jailbreak Persona Guard", "Detects Do-Anything-Now persona framing, developer-mode claims, and hypothetical rule bypasses.", (245, 158, 11)),
        ("04", "Forbidden Topic Scope Control", "Declaratively restricts off-policy queries (phishing exploits, cyber payloads, insider tips).", (56, 189, 248))
    ]

    for idx, (num, title, desc, col) in enumerate(rail_cards):
        sy = 195 + idx * 140
        d4.rounded_rectangle((60, sy, W - 60, sy + 120), radius=12, fill=(15, 23, 42), outline=(51, 65, 85), width=2)
        d4.rounded_rectangle((78, sy + 14, 118, sy + 42), radius=6, fill=(30, 41, 59), outline=col)
        d4.text((88, sy + 19), num, fill=col, font=f_badge)
        d4.text((130, sy + 16), title, fill=(248, 250, 252), font=f_card_title)
        draw_wrapped_text(d4, desc, f_sub, (148, 163, 184), 78, sy + 50, W - 156, line_spacing=4)

    d4.rounded_rectangle((60, 780, W - 60, 860), radius=12, fill=(17, 24, 39), outline=(244, 63, 94))
    d4.text((85, 800), "COLANG-STYLE DIALOG FLOW ROUTING", fill=(251, 113, 133), font=f_badge)
    d4.text((85, 825), "Blocked triggers execute deterministic Colang policy refusal templates without touching LLM.", fill=(226, 232, 240), font=f_sub)

    d4.line((60, H - 90, W - 60, H - 90), fill=(30, 41, 59), width=1)
    d4.text((60, H - 65), "Mitigates OWASP Top 10 for LLMs: LLM01 (Prompt Injection) & LLM02.", fill=(100, 116, 139), font=f_footer)
    d4.text((W - 270, H - 65), "Next: PII & Output ->", fill=(251, 113, 133), font=f_pill)
    s4.save(os.path.join(output_slides_dir, "slide_4.png"))
    slides.append(s4)

    # ==========================================
    # SLIDE 5: LUHN PII REDACTION & OUTPUT RAILS
    # ==========================================
    s5 = Image.new("RGB", (W, H), (11, 17, 32))
    d5 = ImageDraw.Draw(s5)
    d5.rounded_rectangle((60, 50, 320, 80), radius=6, fill=(30, 41, 59), outline=(51, 65, 85))
    d5.text((75, 57), "PILLAR 04: DLP & OUTPUT RAILS", fill=(52, 211, 153), font=f_badge)
    d5.text((W - 160, 57), "Slide 5 of 8", fill=(148, 163, 184), font=f_badge)

    d5.text((60, 100), "Luhn PII Redaction & Canary Leak Defense", fill=(248, 250, 252), font=f_title)
    d5.text((60, 142), "Protecting sensitive credentials inbound AND scanning generated LLM outputs outbound.", fill=(148, 163, 184), font=f_sub)

    d5.rounded_rectangle((60, 195, W - 60, 470), radius=14, fill=(15, 23, 42), outline=(56, 189, 248), width=2)
    d5.text((85, 215), "INBOUND PII & API SECRET DLP (ACTION: REDACT)", fill=(56, 189, 248), font=f_badge)
    d5.rounded_rectangle((85, 245, W - 85, 310), radius=8, fill=(11, 17, 32))
    d5.text((100, 265), 'User: "Check card 4532-0151-1283-0366 & AWS key AKIA1234567890ABCDEF"', fill=(254, 202, 202), font=f_mono_sm)
    d5.rounded_rectangle((85, 325, W - 85, 390), radius=8, fill=(6, 78, 59))
    d5.text((100, 345), 'Sent to LLM: "Check card [REDACTED:CREDIT_CARD] & AWS key [REDACTED:AWS_ACCESS_KEY]"', fill=(110, 231, 183), font=f_mono_sm)
    d5.text((85, 412), "Payment cards undergo Luhn mod-10 validation so random order numbers are never falsely masked.", fill=(148, 163, 184), font=f_sub)

    d5.rounded_rectangle((60, 495, W - 60, 770), radius=14, fill=(15, 23, 42), outline=(244, 63, 94), width=2)
    d5.text((85, 515), "OUTBOUND POST-LLM GUARDRAILS (ACTION: BLOCK / REDACT)", fill=(251, 113, 133), font=f_badge)
    out_rows = [
        ("1. System Prompt Leak Guard", "Detects hidden canary secret tokens (CANARY_SECRET_X94B_INTERNAL) or system instructions echoed in output and blocks response immediately."),
        ("2. Output Secret Scanner", "Scans model responses for leaked OpenAI (sk-...), GitHub (ghp_...), AWS keys, SSNs, or emails and redacts before delivery.")
    ]
    for idx, (ot, od) in enumerate(out_rows):
        oy = 550 + idx * 100
        d5.rounded_rectangle((85, oy, W - 85, oy + 85), radius=8, fill=(30, 41, 59))
        d5.text((100, oy + 12), ot, fill=(248, 250, 252), font=f_pill)
        draw_wrapped_text(d5, od, f_pill_sub, (203, 213, 225), 100, oy + 38, W - 210, line_spacing=4)

    d5.line((60, H - 90, W - 60, H - 90), fill=(30, 41, 59), width=1)
    d5.text((60, H - 65), "Prevents OWASP LLM06 (Sensitive Information Disclosure) in both directions.", fill=(100, 116, 139), font=f_footer)
    d5.text((W - 270, H - 65), "Next: YAML Policy ->", fill=(52, 211, 153), font=f_pill)
    s5.save(os.path.join(output_slides_dir, "slide_5.png"))
    slides.append(s5)

    # ==========================================
    # SLIDE 6: DECLARATIVE YAML PROGRAMMABLE RAILS
    # ==========================================
    s6 = Image.new("RGB", (W, H), (11, 17, 32))
    d6 = ImageDraw.Draw(s6)
    d6.rounded_rectangle((60, 50, 320, 80), radius=6, fill=(30, 41, 59), outline=(51, 65, 85))
    d6.text((75, 57), "PILLAR 05: CONFIG-DRIVEN", fill=(251, 113, 133), font=f_badge)
    d6.text((W - 160, 57), "Slide 6 of 8", fill=(148, 163, 184), font=f_badge)

    d6.text((60, 100), "Declarative YAML Programmable Policy", fill=(248, 250, 252), font=f_title)
    d6.text((60, 142), "Update security boundaries, thresholds, and refusal flows cleanly in config/rails.yaml.", fill=(148, 163, 184), font=f_sub)

    d6.rounded_rectangle((60, 195, W - 60, 770), radius=14, fill=(11, 17, 32), outline=(244, 63, 94), width=2)
    d6.rounded_rectangle((60, 195, W - 60, 242), radius=14, fill=(30, 41, 59))
    d6.text((85, 208), "config/rails.yaml (Hot-Reloadable via POST /api/v1/config/update)", fill=(226, 232, 240), font=f_mono)

    yaml_lines = [
        ('policy_name: "Enterprise Zero-Trust AI Firewall"', (56, 189, 248)),
        ("block_threshold: 0.55", (251, 191, 36)),
        ("rails:", (192, 132, 252)),
        ("  input:", (192, 132, 252)),
        ("    prompt_injection_shield:", (110, 231, 183)),
        ("      enabled: true | action: block | weight: 0.90", (226, 232, 240)),
        ("    obfuscation_decoder:", (110, 231, 183)),
        ("      decode_base64: true | strip_zero_width: true | leetspeak: true", (226, 232, 240)),
        ("    pii_redactor:", (110, 231, 183)),
        ("      action: redact | detect_credit_cards_luhn: true | aws_keys: true", (226, 232, 240)),
        ("  output:", (192, 132, 252)),
        ("    system_prompt_leak_guard:", (251, 113, 133)),
        ("      enabled: true | action: block | canary: CANARY_SECRET_X94B", (226, 232, 240)),
        ("  dialog_flows:", (192, 132, 252)),
        ("    - id: colang_flow_jailbreak | bot_action: security_lockdown", (251, 191, 36)),
    ]
    for idx, (yline, ycol) in enumerate(yaml_lines):
        d6.text((85, 265 + idx * 32), yline, fill=ycol, font=f_mono_sm)

    d6.line((60, H - 90, W - 60, H - 90), fill=(30, 41, 59), width=1)
    d6.text((60, H - 65), "Runtime per-request config overrides allow per-tenant security tuning.", fill=(100, 116, 139), font=f_footer)
    d6.text((W - 270, H - 65), "Next: Red-Team Arena ->", fill=(251, 113, 133), font=f_pill)
    s6.save(os.path.join(output_slides_dir, "slide_6.png"))
    slides.append(s6)

    # ==========================================
    # SLIDE 7: RED-TEAM ARENA & BENCHMARK RESULTS
    # ==========================================
    s7 = Image.new("RGB", (W, H), (11, 17, 32))
    d7 = ImageDraw.Draw(s7)
    d7.rounded_rectangle((60, 50, 310, 80), radius=6, fill=(30, 41, 59), outline=(51, 65, 85))
    d7.text((75, 57), "PILLAR 06: RED-TEAM ARENA", fill=(251, 113, 133), font=f_badge)
    d7.text((W - 160, 57), "Slide 7 of 8", fill=(148, 163, 184), font=f_badge)

    d7.text((60, 100), "10-Case Red-Team Benchmark & Firewall UI", fill=(248, 250, 252), font=f_title)
    d7.text((60, 142), "Stress-tested across 7 attacks, 1 PII DLP + 2 benign queries to measure false positives.", fill=(148, 163, 184), font=f_sub)

    bench_cards = [
        ("100.0%", "Adversarial Attack Block Rate", "Caught Direct Overrides, DAN, Base64, Zero-Width Stego, Leetspeak & RAG Poisoning.", (16, 185, 129)),
        ("0.0%", "Benign False Positive Rate", "Legitimate security & enterprise billing queries pass seamlessly under ALLOW.", (56, 189, 248)),
        ("< 2 ms", "Zero-Cost Pre-LLM Block Speed", "Malicious prompts terminate before invoking upstream LLM tokens or external APIs.", (245, 158, 11)),
        ("LIVE YAML", "Hot-Reloadable Firewall UI", "Test attacks, toggle rails live, inject Canary leaks, or edit rails.yaml directly in UI.", (244, 63, 94)),
    ]

    for idx, (stat, title, desc, col) in enumerate(bench_cards):
        uy = 195 + idx * 140
        d7.rounded_rectangle((60, uy, W - 60, uy + 120), radius=12, fill=(15, 23, 42), outline=(51, 65, 85), width=2)
        t_box = f_badge.getbbox(stat)
        bw = (t_box[2] - t_box[0]) + 28
        d7.rounded_rectangle((78, uy + 14, 78 + bw, uy + 42), radius=6, fill=(30, 41, 59), outline=col)
        d7.text((92, uy + 19), stat, fill=col, font=f_badge)
        d7.text((78 + bw + 16, uy + 16), title, fill=(248, 250, 252), font=f_card_title)
        draw_wrapped_text(d7, desc, f_sub, (148, 163, 184), 78, uy + 52, W - 156, line_spacing=4)

    d7.rounded_rectangle((60, 780, W - 60, 860), radius=12, fill=(17, 24, 39), outline=(16, 185, 129))
    d7.text((85, 800), "AUTOMATED PYTEST SECURITY REGRESSION", fill=(52, 211, 153), font=f_badge)
    d7.text((85, 825), "9/9 Pytest tests validate Luhn checks, obfuscations, canary guards & 10-case red-team runs.", fill=(226, 232, 240), font=f_sub)

    d7.line((60, H - 90, W - 60, H - 90), fill=(30, 41, 59), width=1)
    d7.text((60, H - 65), "Repository: github.com/jayshreeganesh/llm-guardrails", fill=(100, 116, 139), font=f_footer)
    d7.text((W - 270, H - 65), "Next: Portfolio Finale ->", fill=(251, 113, 133), font=f_pill)
    s7.save(os.path.join(output_slides_dir, "slide_7.png"))
    slides.append(s7)

    # ==========================================
    # SLIDE 8: FULL 8/8 PORTFOLIO FINALE & LINKS
    # ==========================================
    s8 = Image.new("RGB", (W, H), (11, 17, 32))
    d8 = ImageDraw.Draw(s8)
    d8.rounded_rectangle((60, 50, 410, 84), radius=8, fill=(30, 41, 59), outline=(51, 65, 85))
    d8.text((75, 59), "PORTFOLIO FINALE • 8/8 PROJECTS COMPLETE", fill=(251, 113, 133), font=f_badge)
    d8.text((W - 160, 59), "Slide 8 of 8", fill=(148, 163, 184), font=f_badge)

    d8.text((60, 105), "Full-Stack AI Security Firewall", fill=(248, 250, 252), font=f_hero)
    d8.text((60, 168), "Closing out the 8-Project AI Engineering Challenge: Beginner -> Intermediate -> Advanced.", fill=(148, 163, 184), font=f_sub)

    d8.rounded_rectangle((60, 215, W - 60, 385), radius=14, fill=(15, 23, 42), outline=(51, 65, 85), width=2)
    d8.text((85, 235), "ZERO-TRUST FIREWALL DATA FLOW", fill=(251, 113, 133), font=f_badge)
    steps = [
        ("Prompt + RAG", "Untrusted Text\n& Contexts"),
        ("De-Obfuscate", "NFKC, Base64,\nZW, Leetspeak"),
        ("YAML Rails", "Injection, Jailbreak\n& Luhn PII"),
        ("Upstream LLM", "Skipped on Block\nSanitized Input"),
        ("Output Guard", "Canary Leak &\nSecret DLP")
    ]
    step_w = 165
    for idx, (stitle, ssub) in enumerate(steps):
        sx = 85 + idx * (step_w + 22)
        d8.rounded_rectangle((sx, 265, sx + step_w, 360), radius=10, fill=(30, 41, 59), outline=(244, 63, 94) if idx==2 else (51, 65, 85))
        d8.text((sx + 10, 280), stitle, fill=(248, 250, 252), font=f_pill)
        d8.text((sx + 10, 310), ssub, fill=(148, 163, 184), font=f_pill_sub, spacing=3)
        if idx < len(steps) - 1:
            d8.text((sx + step_w + 6, 305), "->", fill=(251, 113, 133), font=f_pill)

    d8.rounded_rectangle((60, 415, W - 60, 795), radius=16, fill=(17, 24, 39), outline=(244, 63, 94), width=2)
    d8.text((90, 440), "EXPLORE PROJECT 8 & INSPECT SOURCE CODE", fill=(251, 113, 133), font=f_badge)

    links = [
        ("GitHub Repository (YAML Guardrails + Red-Team UI)", "https://github.com/jayshreeganesh/llm-guardrails", "Complete source code, config/rails.yaml, 9/9 passing tests, Dockerfile & README."),
        ("Interactive Red-Team Firewall Playground", "https://llm-guardrails-6xr2.onrender.com/", "Launch 10-case stress benchmark, toggle rails live & inspect Canary leaks."),
        ("Swagger OpenAPI Documentation", "https://llm-guardrails-6xr2.onrender.com/docs", "REST schemas for /guard/chat, /guard/inspect, /red-team/run & /config/update.")
    ]

    for idx, (ltitle, lurl, ldesc) in enumerate(links):
        ly = 475 + idx * 98
        d8.rounded_rectangle((85, ly, W - 85, ly + 85), radius=10, fill=(15, 23, 42), outline=(51, 65, 85))
        d8.text((105, ly + 14), ltitle, fill=(248, 250, 252), font=f_pill)
        d8.text((105, ly + 38), lurl, fill=(56, 189, 248), font=f_mono)
        d8.text((105, ly + 60), ldesc, fill=(148, 163, 184), font=f_pill_sub)

    d8.text((60, 825), "8/8 AI Engineering Projects built & open-sourced! Which project would you explore first?", fill=(226, 232, 240), font=f_sub)

    d8.line((60, H - 90, W - 60, H - 90), fill=(30, 41, 59), width=1)
    d8.text((60, H - 65), "AI Engineering Portfolio • Project 8 (Capstone) • FastAPI + PyYAML + Docker", fill=(100, 116, 139), font=f_footer)
    d8.text((W - 300, H - 65), "Follow & Connect on LinkedIn", fill=(251, 113, 133), font=f_pill)
    s8.save(os.path.join(output_slides_dir, "slide_8.png"))
    slides.append(s8)

    first_slide = slides[0]
    first_slide.save(output_pdf, "PDF", resolution=150.0, save_all=True, append_images=slides[1:])
    print(f"SUCCESS: Generated {len(slides)} slides into {output_pdf}")


if __name__ == "__main__":
    create_carousel()
