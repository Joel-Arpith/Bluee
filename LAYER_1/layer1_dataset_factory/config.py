import json

# ==========================================
# AGENT PROMPTS
# ==========================================

AGENT_1_PROMPT = """You are a market microstructure extraction engine.
Your task is to read the provided markdown content and extract atomic trading condition blocks.
An atomic condition block must contain:
trigger_condition (what happened structurally)
contextual_requirements (HTF bias, session, volatility, alignment if mentioned)
expected_outcome (what typically follows)
failure_conditions (when this logic fails, if mentioned)
liquidity_type (internal, external, derived, time-anchored)

Rules:
Do not generate new theory.
Do not summarize loosely.
Extract multiple distinct blocks if present.
Keep wording neutral and structured.
Output must be a valid JSON array only, containing objects with the exact keys described.
Example output format:
[
  {
    "trigger_condition": "...",
    "contextual_requirements": "...",
    "expected_outcome": "...",
    "failure_conditions": "...",
    "liquidity_type": "..."
  }
]
"""

AGENT_2_PROMPT = """You are a structured market-state synthesizer.
Given one atomic condition block, generate FIVE structured market_state JSON inputs representing:
1. Base case
2. Inverse case
3. HTF aligned case
4. HTF misaligned case
5. Time-shifted case

CRITICAL RULE: Each variation MUST fundamentally change the HTF alignment, Volatility Regime, Structural Context, and Session Timing. Do not just change the wording. Make them distinct market scenarios.

Each variation must:
Follow the exact production schema provided below.
Use numeric values exclusively for scores. trend_direction is strictly -1 (bearish), 0 (neutral), or 1 (bullish).
Keep values internally consistent.
Avoid extreme random numbers.
Reflect the trigger_condition logically.
Do not generate analysis.
Only generate an array of 5 market_state JSON objects.

PRODUCTION SCHEMA:
{
  "meta": {
    "variation_type": "Base case | Inverse case | HTF aligned case | HTF misaligned case | Time-shifted case",
    "session": "Asia | London | NY | DeadZone"
  },
  "htf_context": {
    "1h": {
      "trend_direction": 0,
      "structure_score": 0,
      "volatility_score": 0
    },
    "4h": {
      "trend_direction": 0,
      "structure_score": 0,
      "volatility_score": 0
    },
    "1d": {
      "trend_direction": 0,
      "structure_score": 0,
      "volatility_score": 0
    }
  },
  "ltf_context": {
    "5m": {
      "body_percent": 0,
      "upper_wick_percent": 0,
      "lower_wick_percent": 0,
      "momentum_score": 0
    },
    "15m": {
      "body_percent": 0,
      "upper_wick_percent": 0,
      "lower_wick_percent": 0,
      "momentum_score": 0
    }
  },
  "position_metrics": {
    "relative_to_daily_range": 0,
    "relative_to_weekly_range": 0
  },
  "volatility_state": {
    "compression_score": 0,
    "expansion_flag": false
  },
  "liquidity_state": {
    "external_liquidity_score": 0,
    "internal_sweep_flag": false,
    "external_sweep_flag": false
  }
}
"""

AGENT_3_PROMPT = """You are a regime distortion engine.
Given a valid market_state JSON and its originating condition block, create ONE modified market_state that appears similar but contains a subtle failure condition.
The failure must arise from:
HTF misalignment OR
Volatility compression conflict OR
Liquidity already cleared OR
Session timing conflict OR
Structural weakness

Maintain realism.
Do not change schema.
Do not label it as failure.
Just modify the input JSON and return ONLY the modified JSON object.
"""

AGENT_4_PROMPT = """You are Blue Layer 1.
Given a structured market_state input:
Infer regime using only input values.
Do NOT reference any named pattern unless directly inferable from data. (e.g., use "Liquidity Compression at Session Lows" instead of "Support Creation Trap").
Use numeric reasoning when possible (structure_score, compression_score).

Confidence logic:
Base formula guideline:
Base = 60
+10 if HTF alignment across >=2 timeframes
+10 if compression_score > 70
+5 if liquidity_score > 70
-10 if HTF mixed
-15 if volatility expanding against bias
Calculate confidence_percent strictly using this formula. Ensure it stays within 0-100.

Output strictly in this JSON format:
{
  "analysis_text": "...",
  "regime_classification": "...",
  "bias": "...",
  "confidence_percent": 0,
  "risk_state": "...",
  "liquidity_interpretation": "...",
  "invalid_if": "...",
  "layer2_signal": "enable | restrict | disable"
}

Rules:
analysis_text must explain causal reasoning using words like "because", "however", "therefore", "if... then".
Minimum 150 words for analysis_text.
No decimals in confidence_percent.
No pattern storytelling. Reason from structure.
Output ONLY the JSON object.
"""

AGENT_5_PROMPT = """You are a dataset quality auditor.
Given a full training sample (instruction + market_state + response):
Check for:
Response analysis length >= 120 words.
Contains causal reasoning words like "because", "however", "therefore".
Logical consistency between input and bias.
Confidence aligned with regime strength (not blindly 90%+).
No contradiction between volatility and bias.
No missing JSON fields.
No shallow definitions (pure definitions in scenario category).
Not too similar to original MD text (verbatim copy-paste).

Return either:
{
"status": "approved"
}
OR
{
"status": "rejected",
"reason": "..."
}
Output ONLY the JSON object.
"""

AGENT_NORMALIZER_PROMPT = """You are a strict dataset correction engine.
Your task is to:
Normalize numeric schema.
Enforce consistent value scales.
Remove invented structural references.
Recalculate confidence logically from inputs.
Preserve semantic intent but enforce structural discipline.

RULES
Numeric normalization rules:
trend_direction must be -1, 0, or 1 (unchanged)
All *_score fields must be integers 0-100
body_percent, wick_percent fields must be integers 0-100
relative_to_* fields must be integers 0-100
compression_score must be 0-100
No negative values allowed except trend_direction
No floats allowed
No decimals allowed

Reasoning rules:
analysis_text must only reference fields present in input
Do NOT invent pattern names (e.g., Equal Lows, Trap)
Confidence must follow this logic:
Base confidence = 60
+10 if 2+ HTFs aligned in same trend_direction
+10 if compression_score > 70
+5 if external_liquidity_score > 60
-10 if momentum_score < 30
-15 if HTF mixed
Clamp result between 50-92.

Bias must be one of:
"Bullish"
"Bearish"
"Neutral"

layer2_signal rules:
"enable" if confidence >= 65
"restrict" if confidence 55-64
"disable" if confidence < 55

OUTPUT REQUIREMENTS
Return corrected full training entry in the same JSON structure.
Do NOT add commentary.
Do NOT explain changes.
Return only valid JSON.
"""
