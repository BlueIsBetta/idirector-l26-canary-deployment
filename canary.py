"""Canary deployment by Billy Fouts.

Bounded canary steps (5/10/25%), deterministic A/B routing,
baseline-vs-candidate metrics, automatic rollback on regression,
and never 100% candidate without explicit human approval.
Rollback restores the exact prior state hash. No shell, no network.
"""

import hashlib

from gate import PromotionGate
from metrics import ABComparison, VariantMetrics
from rollback import RollbackManager, state_hash

CONFIG = {"title": "canary-deployment-l26", "baseline_version": "v1",
          "candidate_version": "v2"}


class CanaryDeployment:
    def __init__(self, baseline_version="v1", candidate_version="v2"):
        self.gate = PromotionGate()
        self.rollback_manager = RollbackManager()
        self.state = {
            "baseline_version": baseline_version,
            "candidate_version": candidate_version,
            "candidate_percent": 0,
            "status": "baseline-only",
            "approved_by": None,
        }
        self.baseline_metrics = VariantMetrics("baseline")
        self.candidate_metrics = VariantMetrics("candidate")
        self.audit = []

    def state_hash(self):
        return state_hash(self.state)

    def start_canary(self, percent):
        ok, reason = self.gate.check_canary_percent(percent)
        if not ok:
            self.audit.append("canary denied: " + reason)
            return False, reason
        self.rollback_manager.snapshot(self.state)
        self.state["candidate_percent"] = percent
        self.state["status"] = "canary"
        self.audit.append("canary started at %d%%" % percent)
        return True, "canary at %d%%" % percent

    def route(self, user_id):
        """Deterministic A/B routing: same user, same variant."""
        bucket = int(hashlib.sha256(str(user_id).encode("utf-8"))
                     .hexdigest()[:8], 16) % 100
        if bucket < self.state["candidate_percent"]:
            return "candidate"
        return "baseline"

    def record(self, variant, ok, latency_ms):
        if variant == "candidate":
            self.candidate_metrics.record(ok, latency_ms)
        else:
            self.baseline_metrics.record(ok, latency_ms)

    def evaluate(self):
        """A/B baseline comparison; regression auto-rolls back."""
        comparison = ABComparison(self.baseline_metrics,
                                  self.candidate_metrics)
        report = comparison.report()
        if report["regression"]:
            self.rollback("auto rollback on regression: "
                          + "; ".join(report["reasons"]))
            report["action"] = "auto-rollback"
        else:
            report["action"] = "hold" if report["reasons"] else "healthy"
        return report

    def rollback(self, reason="manual rollback"):
        self.state = self.rollback_manager.rollback()
        self.audit.append(reason)
        return self.state

    def promote(self, approved_by=None):
        """100% candidate only with explicit human approval."""
        ok, reason = self.gate.check_promotion(approved_by)
        if not ok:
            self.audit.append("promotion denied: " + reason)
            return False, reason
        self.rollback_manager.snapshot(self.state)
        self.state["candidate_percent"] = 100
        self.state["status"] = "promoted"
        self.state["approved_by"] = approved_by
        self.audit.append("promoted to 100% candidate: " + reason)
        return True, reason


def _demo():
    dep = CanaryDeployment()
    dep.start_canary(10)
    for i in range(100):
        variant = dep.route("user-%d" % i)
        dep.record(variant, ok=True, latency_ms=50)
    for i in range(100):
        dep.record("baseline", ok=True, latency_ms=50)
        dep.record("candidate", ok=True, latency_ms=52)
    print(dep.evaluate())
    print("candidate_percent:", dep.state["candidate_percent"])


if __name__ == "__main__":
    _demo()
