"""
K4 core harness helpers — v59.20.3 LOCKED

Purpose:
    Library-only helper module for Kryptos K4 bookkeeping, constants,
    crib checks, keyed alphabets, quadgram-detector loading, and JSON export.

Current research alignment:
    - Current state: v59.20.2 audit-cleaned / v59.20.3 enriched tooling.
    - Pipeline status: LOCKED.
    - ready_to_run_experiments: []
    - next_experiment_id: E856, status: BLOCKED.
    - No new experiments may be run from this module without explicit user approval.

This file intentionally contains no automatic K4 search loop.
"""

from __future__ import annotations

import hashlib
import json
import math
import os
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Iterable, List, Mapping, Optional, Sequence, Tuple

K4_CT = "OBKRUOXOGHULBSOLIFBBWFLRVQQPRNGKSSOTWTQSJQSSEKZZWATJKLUDIAWINFBNYPVTTMZFPKWGDKZXTJCDIGKUHUAUEKCAR"
K4_LEN = 97
CRIBS: List[Tuple[int, str]] = [(21, "EASTNORTHEAST"), (63, "BERLINCLOCK")]
AZ = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
KRYPTOS_ALPHABET = "KRYPTOSABCDEFGHIJLMNQUVWXZ"

# Historical thresholds retained for reproducibility; do not imply approval to run searches.
QUAD_Z_THRESHOLD = -5.4817518799020695
QUAD_STRONG_THRESHOLD = -5.95
EXPECTED_QUADGRAM_SHA256 = "fb66e1bebbcd36f4a7f173cafa3bd68e5cd729a3c94b2bd803aa47337e820586"

PIPELINE_STATUS = "LOCKED"
READY_TO_RUN_EXPERIMENTS: List[str] = []
NEXT_EXPERIMENT_ID = "E856"
NEXT_EXPERIMENT_STATUS = "BLOCKED"
TOOL_VERSION = "v59.20.3_locked"


def assert_pipeline_locked() -> None:
    """Fail closed if a caller tries to treat this helper as an approved experiment runner."""
    if PIPELINE_STATUS != "LOCKED" or READY_TO_RUN_EXPERIMENTS:
        raise RuntimeError("K4 pipeline guardrail violation: expected LOCKED and no ready experiments.")


def normalize_az(text: str) -> str:
    """Return uppercase A-Z only."""
    return re.sub(r"[^A-Z]", "", text.upper())


def validate_k4_constants() -> None:
    """Validate core K4 constants and crib bounds."""
    if len(K4_CT) != K4_LEN:
        raise ValueError(f"K4_CT length must be {K4_LEN}, got {len(K4_CT)}")
    for pos, crib in CRIBS:
        if pos < 0 or pos + len(crib) > K4_LEN:
            raise ValueError(f"Crib out of bounds: {(pos, crib)}")
        if normalize_az(crib) != crib:
            raise ValueError(f"Crib must be uppercase A-Z: {crib}")


def count_crib_matches(candidate_plaintext: str, cribs: Sequence[Tuple[int, str]] = CRIBS) -> Dict[str, Any]:
    """Count exact character matches against known K4 cribs at fixed positions."""
    pt = normalize_az(candidate_plaintext)
    details = []
    total = 0
    possible = 0
    for pos, crib in cribs:
        seg = pt[pos:pos + len(crib)]
        matches = sum(1 for a, b in zip(seg, crib) if a == b)
        possible += len(crib)
        total += matches
        details.append({"pos": pos, "crib": crib, "segment": seg, "matches": matches, "length": len(crib)})
    return {"matches": total, "possible": possible, "details": details}


def make_keyed_alphabet(keyword: str, base_alphabet: str = AZ) -> str:
    """Create a deduplicated keyed alphabet over base_alphabet."""
    key = normalize_az(keyword)
    seen = set()
    out = []
    for ch in key + base_alphabet:
        if ch in base_alphabet and ch not in seen:
            seen.add(ch)
            out.append(ch)
    if len(out) != len(set(base_alphabet)):
        raise ValueError("Keyed alphabet generation failed to cover base alphabet exactly once.")
    return "".join(out)


def sha256_file(path: str | os.PathLike[str]) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def load_quadgram_detector(path: str | os.PathLike[str], expected_sha256: str = EXPECTED_QUADGRAM_SHA256) -> Dict[str, Any]:
    """
    Load and validate a quadgram resource file.

    This is intentionally generic: it returns parsed JSON if the file is JSON,
    otherwise raw lines. Callers must adapt scoring code explicitly and document provenance.
    """
    p = Path(path)
    actual = sha256_file(p)
    if expected_sha256 and actual != expected_sha256:
        raise ValueError(f"Quadgram SHA256 mismatch: expected {expected_sha256}, got {actual}")
    text = p.read_text(encoding="utf-8", errors="replace")
    try:
        payload = json.loads(text)
        kind = "json"
    except json.JSONDecodeError:
        payload = [line.strip() for line in text.splitlines() if line.strip()]
        kind = "lines"
    return {"path": str(p), "sha256": actual, "kind": kind, "payload": payload}


def export_experiment_result(
    result: Mapping[str, Any],
    output_path: str | os.PathLike[str],
    *,
    experiment_id: Optional[str] = None,
    source_notes: Optional[Mapping[str, Any]] = None,
    allow_experiment: bool = False,
) -> str:
    """
    Export a JSON result with locked-pipeline metadata.

    By default this refuses to export an E856+ experiment result as if it had been run.
    Use for library diagnostics or explicitly approved work only.
    """
    assert_pipeline_locked()
    if experiment_id and experiment_id == NEXT_EXPERIMENT_ID and not allow_experiment:
        raise RuntimeError("E856 is BLOCKED. Explicit approval and allow_experiment=True required.")
    payload = {
        "tool_version": TOOL_VERSION,
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "pipeline_status": PIPELINE_STATUS,
        "ready_to_run_experiments": READY_TO_RUN_EXPERIMENTS,
        "next_experiment_id": NEXT_EXPERIMENT_ID,
        "next_experiment_status": NEXT_EXPERIMENT_STATUS,
        "experiment_id": experiment_id,
        "source_notes": dict(source_notes or {}),
        "result": dict(result),
    }
    path = Path(output_path)
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    return str(path)


validate_k4_constants()

if __name__ == "__main__":
    # Structural self-test only; no K4 search or experiment.
    assert_pipeline_locked()
    assert len(K4_CT) == 97
    assert make_keyed_alphabet("KRYPTOS").startswith("KRYPTOS")
    print(json.dumps({"status": "SELFTEST_OK", "tool_version": TOOL_VERSION, "pipeline_status": PIPELINE_STATUS}, indent=2))
