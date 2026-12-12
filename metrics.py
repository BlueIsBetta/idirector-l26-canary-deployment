"""A/B metrics for canary deployment by Billy Fouts (L26).

Stable cohort is the baseline; candidate is judged against the
baseline AND absolute thresholds: error rate, p95 latency, and
business metric. Any breach fails the gate.
"""


class MetricsWindow:
    def __init__(self):
        self.requests = 0
        self.errors = 0
        self.latencies = []
        self.business_total = 0.0

    def record(self, ok, latency_ms, business=1.0):
        self.requests += 1
        if not ok:
            self.errors += 1
        self.latencies.append(float(latency_ms))
        self.business_total += float(business)

    def error_rate(self):
        if not self.requests:
            return 0.0
        return self.errors / self.requests

    def p95_latency(self):
        if not self.latencies:
            return 0.0
        ordered = sorted(self.latencies)
        index = min(len(ordered) - 1,
                    int(0.95 * len(ordered)))
        return ordered[index]

    def business_metric(self):
        if not self.requests:
            return 0.0
        return self.business_total / self.requests

    def summary(self):
        return {"requests": self.requests,
                "error_rate": self.error_rate(),
                "p95_latency": self.p95_latency(),
                "business_metric": self.business_metric()}


class GateThresholds:
    def __init__(self, max_error_rate=0.05,
                 max_p95_latency=500.0,
                 min_business_ratio=0.95):
        self.max_error_rate = max_error_rate
        self.max_p95_latency = max_p95_latency
        self.min_business_ratio = min_business_ratio


def compare_ab(stable, candidate, thresholds):
    """A/B baseline comparison + absolute metric gate."""
    s = stable.summary()
    c = candidate.summary()
    breaches = []
    if c["error_rate"] > thresholds.max_error_rate:
        breaches.append("error_rate")
    if c["p95_latency"] > thresholds.max_p95_latency:
        breaches.append("p95_latency")
    if s["business_metric"] > 0:
        ratio = c["business_metric"] / s["business_metric"]
        if ratio < thresholds.min_business_ratio:
            breaches.append("business_metric")
    return {"stable": s, "candidate": c,
            "breaches": breaches,
            "breached": bool(breaches)}
