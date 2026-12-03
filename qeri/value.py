"""Synthetic value benchmark reference. No causal, clinical, ZK or quantum claims."""
from dataclasses import asdict, dataclass
from math import isfinite
from qeri.core import Harness, Receipt, verify_receipt, digest

POLICY = "qeri-value-v1"

@dataclass(frozen=True)
class Arm:
    units: int
    successful: int
    adverse: int
    cost_cents: int

    def __post_init__(self):
        if any(type(v) is not int for v in asdict(self).values()):
            raise ValueError("integer counts and cents required")
        if not (self.units > 0 and 0 <= self.successful <= self.units
                and 0 <= self.adverse <= self.units and self.cost_cents > 0):
            raise ValueError("invalid counts or cost")

def evaluate(baseline: Arm, candidate: Arm) -> dict:
    """Strict dual gate: higher success rate, lower cost/unit, no higher adverse rate."""
    b, c = baseline, candidate
    quality_up = c.successful*b.units > b.successful*c.units
    cost_down = c.cost_cents*b.units < b.cost_cents*c.units
    safety_ok = c.adverse*b.units <= b.adverse*c.units
    return {
        "quality_improved": quality_up, "cost_reduced": cost_down,
        "safety_not_worse": safety_ok, "accepted": quality_up and cost_down and safety_ok,
        "baseline_success_rate": b.successful/b.units,
        "candidate_success_rate": c.successful/c.units,
        "baseline_cost_per_unit_usd": b.cost_cents/b.units/100,
        "candidate_cost_per_unit_usd": c.cost_cents/c.units/100,
        "baseline_successes_per_dollar": 100*b.successful/b.cost_cents,
        "candidate_successes_per_dollar": 100*c.successful/c.cost_cents,
        "cost_reduction_fraction": 1-(c.cost_cents*b.units)/(b.cost_cents*c.units)
    }

def issue(harness: Harness, domain: str, baseline: Arm, candidate: Arm, benchmark_id: str) -> Receipt:
    if domain not in ("ai", "healthcare") or not benchmark_id or harness.proof_policy != POLICY:
        raise ValueError("domain, benchmark ID and value policy required")
    result = evaluate(baseline, candidate)
    inputs = {"domain": domain, "benchmark_id": benchmark_id, "synthetic": True,
              "baseline": asdict(baseline), "candidate": asdict(candidate), "result": result}
    return harness.execute("value-benchmark", "evaluate", inputs, approved=result["accepted"])

def verify_value(receipt: Receipt, trusted_key_hex: str) -> bool:
    """Require externally pinned signer and recompute outcome; not source-data validation."""
    try:
        if receipt.public_key_hex != trusted_key_hex or not verify_receipt(receipt, POLICY):
            return False
        e = receipt.evidence
        i = e["inputs"]
        if e["action"] != "evaluate" or e["agent_id"] != "value-benchmark" or e["approved"] is not True:
            return False
        if i["synthetic"] is not True or i["domain"] not in ("ai", "healthcare") or not i["benchmark_id"]:
            return False
        result = evaluate(Arm(**i["baseline"]), Arm(**i["candidate"]))
        return result["accepted"] and digest(result) == digest(i["result"])
    except (KeyError, TypeError, ValueError, AttributeError, OverflowError):
        return False
