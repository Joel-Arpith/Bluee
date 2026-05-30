#!/usr/bin/env bash
# Verify §4.2 conformance across all v2 canonical files in LAYER_1_COMBINED.
# Audits every <SECTION>/<SUBSECTION>.md that lives at the top of a section
# (i.e., NOT inside _v1_archive/) and matches the §4.2 mandatory structure.
# Run from project root: bash LAYER_1_COMBINED/_verify_e5_pilot.sh

set -u

# Roots that contain v2-canonical files. Add new section roots here as more
# sections are rewritten (B/A/D/C/E1/E2/E4).
ROOTS=(
  "LAYER_1_COMBINED/E_REGIME_DETECTION/E5_STRATEGY_INVALIDATION"
  "LAYER_1_COMBINED/E_REGIME_DETECTION/E3_NEWS_VS_NO_NEWS"
)
EXIT_CODE=0

# Files whose name starts with E5. additionally require the E5-only subsections.
# Other v2 files (E3.*, future B.*, etc.) require only §4.2 + at least one numeric threshold.

REQ_SECTIONS=(
  "## Definition"
  "## Mechanics"
  "## Necessary conditions"
  "## Optional conditions"
  "## False positives / look-alikes"
  "## Failure modes"
  "## Invalidations"
  "## Regime / session / volatility scope"
  "## Notes"
)

E5_SUBSECTIONS=(
  "### Detection logic"
  "### Measurable thresholds"
  "### False-positive carve-outs"
  "### Re-enable criteria"
)

echo "=== §4.2 + E5 PILOT VERIFICATION ==="
echo ""

FILES=$(
  for r in "${ROOTS[@]}"; do
    find "$r" -maxdepth 2 -name "*.md" \
      -not -path '*_v1_archive*' \
      -not -name '_*.md' \
      -not -name 'README*.md' \
      2>/dev/null
  done | sort
)
TOTAL=$(echo "$FILES" | wc -l | tr -d ' ')
PASS=0

for f in $FILES; do
  MISSING=()
  for s in "${REQ_SECTIONS[@]}"; do
    if ! grep -qF "$s" "$f"; then
      MISSING+=("$s")
    fi
  done
  # E5-specific subsections only required for E5.*.md files
  basename_file=$(basename "$f")
  if [[ "$basename_file" == E5.* ]]; then
    for s in "${E5_SUBSECTIONS[@]}"; do
      if ! grep -qF "$s" "$f"; then
        MISSING+=("$s")
      fi
    done
  fi
  # numeric-threshold check: at least one digit appears in body
  if ! grep -qE '[0-9]' "$f"; then
    MISSING+=("(no numeric threshold)")
  fi

  if [ ${#MISSING[@]} -eq 0 ]; then
    echo "PASS  $f"
    PASS=$((PASS+1))
  else
    EXIT_CODE=1
    echo "FAIL  $f"
    for m in "${MISSING[@]}"; do
      echo "        missing: $m"
    done
  fi
done

echo ""
echo "=== SUMMARY ==="
echo "Files audited: $TOTAL"
echo "Passing: $PASS"
echo "Failing: $((TOTAL - PASS))"
exit $EXIT_CODE
