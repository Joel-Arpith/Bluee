#!/usr/bin/env python3
"""
md_to_jsonl.py — Convert Layer 1 markdown research files into Layer 2 JSON records.

Walks LAYER_1_COMBINED/ (excluding _v1_archive/), parses each .md file, extracts
whatever it can map to schema v1.0, computes a confidence_score based on §4.2
conformance, and writes one JSON record per source file to
LAYER_2/datasets/concept_records/<section>/<filename>.json.

Files that genuinely have no convertible content (READMEs, indexes) are skipped
and logged.

Usage from project root:
    python3 LAYER_2/tools/md_to_jsonl.py
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Optional

# --- Configuration ---

PROJECT_ROOT = Path(__file__).resolve().parents[2]
SOURCE_ROOT = PROJECT_ROOT / "LAYER_1_COMBINED"
OUTPUT_ROOT = PROJECT_ROOT / "LAYER_2" / "datasets" / "concept_records"
SCHEMA_VERSION = "1.0"

# Files to skip entirely (not concept records)
SKIP_FILENAMES = {
    "README.md",
    "README_v2.md",
    "README_E_REGIME.md",
    "README_MARKET_STRUCTURE.md",
    "README_TIME_SESSION.md",
    "README_FAILURE_PATTERN_MINING.md",
    "_PILOT_INDEX.md",
}

SKIP_PATH_PARTS = {"_v1_archive"}

# --- §7 controlled vocabulary ---

REGIMES = {"trend", "range", "transition"}
VOLATILITIES = {"low", "medium", "high", "unstable", "any"}
SESSIONS = {
    "asia", "london", "new_york", "overlap", "dead",
    "pre_news", "post_news", "any",
}
CONCEPT_TYPES = {
    "liquidity", "structure", "failure", "session",
    "regime", "visual", "invalidation",
}
EVENTS = {
    "liquidity_sweep", "wick_only_sweep", "body_wick_sweep",
    "bos", "choch", "internal_break", "fake_breakout",
    "compression", "expansion", "absorption",
    "failed_reversal", "continuation_after_sweep", "dual_side_sweep",
    "structural_breakdown", "regime_transition", "news_event",
    "data_gap", "session_handoff", "repeated_failure",
    "confidence_decay", "conflict", "global_disable",
    "unspecified",
}
OUTCOMES = {"success", "failure", "ambiguous", "unresolved"}


# --- Section → concept_type inference ---

SECTION_TO_TYPE = {
    "A_LIQUIDITY_CONCEPTS": "liquidity",
    "B_MARKET_STRUCTURE": "structure",
    "C_FAILURE_PATTERN_MINING": "failure",
    "D_TIME_AND_SESSION_BEHAVIOR": "session",
    "E_REGIME_DETECTION": "regime",  # E5/* overridden below
}


# --- Section / concept text heuristics → event tag ---

def infer_event(filepath: Path, body: str, name_lower: str, type_: str) -> str:
    """Best-effort mapping to a §7 event token."""
    p = str(filepath).lower()
    if "e5_strategy_invalidation" in p:
        return {
            "e5.1": "conflict",
            "e5.2": "conflict",
            "e5.3": "news_event",
            "e5.4": "regime_transition",
            "e5.5": "structural_breakdown",
            "e5.6": "repeated_failure",
            "e5.7": "confidence_decay",
            "e5.8": "data_gap",
            "e5.9": "conflict",
            "e5.10": "global_disable",
        }.get(_extract_e5_id(name_lower) or _extract_e5_id(p) or "", "conflict")

    blob = (name_lower + " " + body.lower())[:4000]
    # Priority-ordered keyword match
    rules = [
        ("liquidity_sweep", ["sweep", "liquidity grab", "stop run"]),
        ("wick_only_sweep", ["wick-only", "wick only"]),
        ("body_wick_sweep", ["body+wick", "body wick"]),
        ("bos", ["bos ", "break of structure"]),
        ("choch", ["choch", "change of character"]),
        ("internal_break", ["internal break", "internal structure"]),
        ("fake_breakout", ["fake breakout", "fake break", "fakeout"]),
        ("compression", ["compression", "coil"]),
        ("expansion", ["expansion", "displacement"]),
        ("absorption", ["absorption"]),
        ("failed_reversal", ["failed reversal", "fake reversal"]),
        ("continuation_after_sweep", ["continuation after sweep", "continuation sweep"]),
        ("dual_side_sweep", ["dual side", "dual-side"]),
        ("structural_breakdown", ["structural", "structure failure", "structure breakdown"]),
        ("regime_transition", ["transition", "regime change", "regime transition"]),
        ("news_event", ["news", "nfp", "cpi", "fomc"]),
        ("data_gap", ["data gap", "feed", "frozen quote"]),
        ("session_handoff", ["session", "killzone", "overlap"]),
        ("repeated_failure", ["repeated failure", "cluster"]),
        ("confidence_decay", ["confidence decay", "hesitation", "tilt"]),
        ("conflict", ["conflict", "contradict"]),
        ("global_disable", ["global disable", "kill switch", "kill-switch"]),
    ]
    for event, keys in rules:
        if any(k in blob for k in keys):
            return event
    # type-based fallback
    return {
        "liquidity": "liquidity_sweep",
        "structure": "bos",
        "failure": "fake_breakout",
        "session": "session_handoff",
        "regime": "regime_transition",
        "invalidation": "conflict",
        "visual": "unspecified",
    }.get(type_, "unspecified")


def _extract_e5_id(s: str) -> Optional[str]:
    m = re.search(r"e5\.(10|[1-9])", s.lower())
    return f"e5.{m.group(1)}" if m else None


# --- Markdown parsing helpers ---

H2_RE = re.compile(r"^##\s+(.+?)\s*$", re.MULTILINE)
H1_RE = re.compile(r"^#\s+(.+?)\s*$", re.MULTILINE)
BACKTICK_TOKEN_RE = re.compile(r"`([a-z_]+)`")

# Section-name synonyms in v1 files (catch as many variants as possible).
SECTION_SYNONYMS = {
    "definition": ["definition"],
    "mechanics": ["mechanics"],
    "necessary_conditions": [
        "necessary conditions", "supporting conditions",
        "necessary condition",
    ],
    "optional_conditions": [
        "optional conditions", "optional modifiers",
    ],
    "false_positives": [
        "false positives", "false positives / look-alikes",
        "look-alikes", "misclassification risk",
    ],
    "failure_modes": [
        "failure modes", "failure cases", "failure conditions",
        "outcome", "outcomes",
    ],
    "invalidations": [
        "invalidations", "invalidation", "invalid if",
        "disable conditions", "disablement trigger",
    ],
    "scope": [
        "regime / session / volatility scope",
        "regime/session/volatility scope",
        "scope",
        "regime scope",
        "session scope",
        "volatility scope",
    ],
    "event_tags": ["event tags", "events", "event tag"],
    "outcome_label": ["outcome"],
    "notes": ["notes"],
}


def split_sections(md: str) -> dict[str, str]:
    """Return {lowercase_h2_name: body_text} for every ## section in the doc."""
    sections: dict[str, str] = {}
    matches = list(H2_RE.finditer(md))
    for i, m in enumerate(matches):
        name = re.sub(r"^\d+[\.\)]\s*", "", m.group(1).strip()).lower()
        start = m.end()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(md)
        body = md[start:end].strip()
        sections[name] = body
    # Merge split scope sections (regime scope / session scope / volatility scope)
    # into a single synthetic "scope" key so the converter can extract tokens.
    scope_parts = []
    for key in ("regime scope", "session scope", "volatility scope", "event tags"):
        if key in sections:
            scope_parts.append(sections[key])
    if scope_parts and "scope" not in sections:
        sections["scope"] = "\n".join(scope_parts)
    return sections


def get_section_by_role(sections: dict[str, str], role: str) -> str:
    """Look up a logical role (e.g. 'failure_modes') against many name variants."""
    for synonym in SECTION_SYNONYMS[role]:
        if synonym in sections:
            return sections[synonym]
    return ""


def extract_h1(md: str, fallback: str) -> str:
    m = H1_RE.search(md)
    if m:
        return m.group(1).strip()
    return fallback


def extract_bullets(text: str) -> list[str]:
    """Pull bullet lines, stripping markers and trimming whitespace."""
    if not text:
        return []
    lines = []
    for raw in text.splitlines():
        line = raw.rstrip()
        s = line.lstrip()
        # bullet markers: -, *, 1., 2., **bold pseudo-bullet
        if s.startswith(("- ", "* ", "+ ")):
            lines.append(s[2:].strip())
        elif re.match(r"^\d+\.\s+", s):
            lines.append(re.sub(r"^\d+\.\s+", "", s).strip())
    # de-duplicate while preserving order
    seen, out = set(), []
    for x in lines:
        x = re.sub(r"\s+", " ", x).strip()
        if x and x not in seen:
            seen.add(x)
            out.append(x)
    return out


def extract_controlled_tokens(text: str, vocabulary: set[str]) -> list[str]:
    """Find backtick-wrapped tokens that match the controlled vocabulary."""
    if not text:
        return []
    found = [t for t in BACKTICK_TOKEN_RE.findall(text) if t in vocabulary]
    seen, out = set(), []
    for t in found:
        if t not in seen:
            seen.add(t)
            out.append(t)
    return out


def infer_outcome(name_lower: str, path_lower: str, body_lower: str) -> str:
    if "failure" in name_lower or "failed_" in path_lower or "fail" in path_lower:
        return "failure"
    if "success" in name_lower or "valid" in name_lower or "baseline" in name_lower:
        return "success"
    if any(k in body_lower[:2000] for k in ["ambiguous", "unclear", "uncertain"]):
        return "ambiguous"
    return "unresolved"


def derive_concept_type(filepath: Path) -> str:
    parts = filepath.parts
    for p in parts:
        if p in SECTION_TO_TYPE:
            base = SECTION_TO_TYPE[p]
            # E5 special-case
            if base == "regime" and any("E5_" in q for q in parts):
                return "invalidation"
            return base
    return "regime"  # safe default for E_REGIME content


# --- Confidence scoring ---

def compute_confidence(record: dict) -> float:
    """
    Rough confidence proxy: how much of the schema we could populate from
    structured (non-default) content. Above 0.6 means the source had real
    structured sections; below means we mostly defaulted.
    """
    score = 0.0
    if record["regime"]:
        score += 0.10
    if record["volatility"] != "any":
        score += 0.05
    if record["session"] != "any":
        score += 0.05
    if record["event"] != "unspecified":
        score += 0.10
    if record["outcome"] != "unresolved":
        score += 0.10
    if record["necessary_conditions"]:
        score += 0.15
    if record["optional_conditions"]:
        score += 0.05
    if record["false_positives"]:
        score += 0.15
    if record["failure_modes"]:
        score += 0.15
    if record["invalid_if"]:
        score += 0.10
    return round(min(score, 1.0), 2)


# --- Per-file conversion ---

def convert_file(md_path: Path) -> Optional[dict]:
    text = md_path.read_text(encoding="utf-8", errors="ignore")
    if not text.strip():
        return None

    fallback_name = md_path.stem.replace("_", " ")
    concept_name = extract_h1(text, fallback_name)
    name_lower = concept_name.lower()
    path_lower = str(md_path).lower()
    sections = split_sections(text)

    type_ = derive_concept_type(md_path)
    scope_text = get_section_by_role(sections, "scope")

    regimes = extract_controlled_tokens(scope_text or text, REGIMES)
    volatilities = extract_controlled_tokens(scope_text or text, VOLATILITIES)
    sessions = extract_controlled_tokens(scope_text or text, SESSIONS)

    volatility = volatilities[0] if volatilities else "any"
    session = sessions[0] if sessions else "any"

    event = infer_event(md_path, text, name_lower, type_)
    outcome = infer_outcome(name_lower, path_lower, text.lower())

    record = {
        "concept_name": concept_name,
        "concept_type": type_,
        "regime": regimes,
        "volatility": volatility,
        "session": session,
        "event": event,
        "outcome": outcome,
        "necessary_conditions": extract_bullets(get_section_by_role(sections, "necessary_conditions")),
        "optional_conditions": extract_bullets(get_section_by_role(sections, "optional_conditions")),
        "false_positives": extract_bullets(get_section_by_role(sections, "false_positives")),
        "failure_modes": extract_bullets(get_section_by_role(sections, "failure_modes")),
        "invalid_if": extract_bullets(get_section_by_role(sections, "invalidations")),
        "visual_tags": [],
        "confidence_score": 0.0,
        "source_image": None,
        "source_research_file": str(md_path.relative_to(PROJECT_ROOT)),
        "schema_version": SCHEMA_VERSION,
    }
    record["confidence_score"] = compute_confidence(record)
    return record


# --- Walker ---

def should_skip(path: Path) -> bool:
    if path.name in SKIP_FILENAMES:
        return True
    if any(part in SKIP_PATH_PARTS for part in path.parts):
        return True
    return False


def main() -> int:
    if not SOURCE_ROOT.exists():
        print(f"FATAL: {SOURCE_ROOT} not found", file=sys.stderr)
        return 2

    OUTPUT_ROOT.mkdir(parents=True, exist_ok=True)

    converted = 0
    skipped = 0
    errors = []

    for md_path in sorted(SOURCE_ROOT.rglob("*.md")):
        if should_skip(md_path):
            skipped += 1
            continue
        try:
            record = convert_file(md_path)
            if record is None:
                skipped += 1
                continue
            # mirror source directory structure under datasets/
            rel = md_path.relative_to(SOURCE_ROOT)
            out_path = OUTPUT_ROOT / rel.with_suffix(".json")
            out_path.parent.mkdir(parents=True, exist_ok=True)
            out_path.write_text(
                json.dumps(record, indent=2, ensure_ascii=False) + "\n",
                encoding="utf-8",
            )
            converted += 1
        except Exception as exc:  # pragma: no cover
            errors.append((md_path, str(exc)))

    print(f"converted: {converted}")
    print(f"skipped:   {skipped}")
    print(f"errors:    {len(errors)}")
    for p, e in errors[:10]:
        print(f"  ERR {p}: {e}")
    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main())
