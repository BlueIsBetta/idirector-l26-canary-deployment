"""Canary deployment controller by Billy Fouts (iDIRECTOR L26).

Bounded rollout steps, A/B baseline comparison, automatic rollback
on metric breach, human approval before 100% promotion, and a
hash-chained audit log. Pure Python, no network, no shell.
"""

import hashlib
import json

from gate import ApprovalGate
from metrics import MetricsWindow, GateThresholds, compare_ab
from rollback import RollbackManager

ROLLOUT_STEPS = (1, 5, 10, 25, 50)


class AuditLog:
    """Append-only hash-chained audit log."""

    def __init__(self):
        self.entries = []

    def append(self, event):
        prev = self.entries[-1]["hash"] if self.entries else "genesis"
        body = json.dumps({"event": event, "prev": prev}, sort_keys=True)
        entry = {"event": event, "prev": prev,
                 "hash": hashlib.sha256(body.encode()).hexdigest()}
        self.entries.append(entry)
        return entry

    def verify(self):
        prev = "genesis"
        for entry in self.entries:
            if entry["prev"] != prev:
                return False
            body = json.dumps({"event": entry["event"],
                               "prev": entry["prev"]}, sort_keys=True)
            if hashlib.sha256(body.encode()).hexdigest() != entry["hash"]:
                return False
            prev = entry["hash"]
        return True


class CanaryDeployment:
    """Bounded canary: stable vs candidate, gated, auto-rollback."""

    def __init__(self, stable_version, candidate_version,
                 thresholds=None):
        self.stable_version = stable_version
        self.candidate_version = candidate_version
        self.current_version = stable_version
        self.candidate_percent = 0
        self.thresholds = thresholds or GateThresholds()
        self.gate = ApprovalGate()
        self.rollback_manager = RollbackManager(stable_version)
        self.audit = AuditLog()
        self.metrics = {"stable": MetricsWindow(),
                        "candidate": MetricsWindow()}

    def start(self, percent):
        """Start/advance canary; percent must be a bounded step."""
        if percent not in ROLLOUT_STEPS:
            raise ValueError("rollout step must be one of %r" %
                             (ROLLOUT_STEPS,))
        self.candidate_percent = percent
        self.current_version = self.candidate_version
        self.audit.append("canary %s at %d%%" %
                          (self.candidate_version, percent))
        return True

    def route(self, user_id):
        """Deterministic routing split by hashed user id."""
        bucket = int(hashlib.sha256(
            str(user_id).encode()).hexdigest()[:8], 16) % 100
        if bucket < self.candidate_percent:
            return "candidate"
        return "stable"

    def record(self, cohort, ok, latency_ms, business=1.0):
        self.metrics[cohort].record(ok, latency_ms, business)

    def evaluate(self):
        """A/B compare + metric gate; breach triggers auto rollback."""
        report = compare_ab(self.metrics["stable"],
                            self.metrics["candidate"], self.thresholds)
        if report["breached"]:
            self.rollback("metric breach: " + ", ".join(
                report["breaches"]))
            report["rolled_back"] = True
        else:
            report["rolled_back"] = False
        return report

    def rollback(self, reason):
        """Exact rollback to stable; candidate traffic to zero."""
        restored = self.rollback_manager.rollback(reason)
        self.current_version = restored
        self.candidate_percent = 0
        self.audit.append("rollback to %s: %s" % (restored, reason))
        return restored

    def promote(self, approved_by=None):
        """100% candidate only with explicit human approval."""
        ok, reason = self.gate.check_promotion(approved_by)
        if not ok:
            self.audit.append("promotion denied: " + reason)
            return False, reason
        блоковая завершение.
