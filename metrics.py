"""A/B metrics for canary deployment by Billy Fouts.

Baseline vs candidate comparison with frozen regression thresholds:
error-rate increase and p95 latency increase. Measured numbers only.
"""
import math


class VariantMetrics:
    def __init__(self, name):
        self.name = name
        self.requests = 0
        self.errors = 0
        self.latencies_ms = []

    def record(self, ok, latency_ms):
        self.requests += 1
        if not ok:
            self.errors += 1
        self.latencies_ms.append(float(latency_ms))

    @property
    def error_rate(self):
        return self.errors / self.requests if self.requests else 0.0

    @property
    def p95_ms(self):
        if not self.latencies_ms:
            return 0.0
        ordered = sorted(self.latencies_ms)
        idx = max(0, math.ceil(0.95 * len(ordered)) - 1)
        return ordered[idx]


class ABComparison:
    """Frozen thresholds, decided before the canary runs."""

    CONFIG = {
        "title": "canary-ab-metrics",
        "labels": ["canary", "ab", "metrics", "auto-rollback", "approval-gate"],
        "max_error_rate_increase": 0.02,
        "max_p95_increase_ratio": 1.25,
        "min_samples": 20,
    }

    MAX_ERROR_RATE_INCREASE = CONFIG["max_error_rate_increase"]
    MAX_P95_INCREASE_RATIO = CONFIG["max_p95_increase_ratio"]
    MIN_SAMPLES = CONFIG["min_samples"]

    def __init__(self, baseline, candidate):
        self.baseline = baseline
        self.candidate = candidate

    def regression(self):
        """Return (is_regression, reasons). Insufficient samples is
        not a pass and not a regression: the canary holds."""
        b, c = self.baseline, self.candidate
        if b.requests < self.MIN_SAMPLES or c.requests < self.MIN_SAMPLES:
            return False, ["insufficient samples: baseline=%d candidate=%d"
                           % (b.requests, c.requests)]
        reasons = []
        if c.error_rate - b.error_rate > self.MAX_ERROR_RATE_INCREASE:
            reasons.append("error rate regression: baseline=%.4f candidate=%.4f"
                           % (b.error_rate, c.error_rate))
        if b.p95_ms > 0 and c.p95_ms > b.p95_ms * self.MAX_P95_INCREASE_RATIO:
            reasons.append("p95 latency regression: baseline=%.1fms candidate=%.1fms"
                           % (b.p95_ms, c.p95_ms))
        return bool(reasons), reasons

    def report(self):
        is_reg, reasons = self.regression()
        return {
            "baseline_error_rate": self.baseline.error_rate,
            "candidate_error_rate": self.candidate.error_rate,
            "baseline_p95_ms": self.baseline.p95_ms,
            "candidate_p95_ms": self.candidate.p95_ms,
            "regression": is_reg,
            "reasons": reasons,
        }
