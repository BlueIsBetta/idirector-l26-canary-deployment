"""L26 canary deployment proof by Billy Fouts."""

from canary import CanaryDeployment, ROLLOUT_STEPS
from metrics import MetricsWindow, GateThresholds, compare_ab


def fresh():
    return CanaryDeployment("stable-v1", "candidate-v2")


def feed(d, cohort, n, ok=True, latency=100.0, business=1.0):
    for _ in range(n):
        d.record(cohort, ok, latency, business)


def main():
    d = fresh()
    for bad in (0, 3, 100, -5):
        try:
            d.start(bad)
            raise AssertionError("unbounded step accepted")
        except ValueError:
            pass
    assert ROLLOUT_STEPS == (1, 5, 10, 25, 50)
    print("PASS bounded rollout steps")

    d = fresh()
    assert d.start(10) is True
    assert d.route("user-7") == d.route("user-7")
    cohorts = [d.route("user-%d" % i) for i in range(1000)]
    share = cohorts.count("candidate") / len(cohorts)
    assert 0.05 < share < 0.15, share
    print("PASS routing split exact")

    stable, candidate = MetricsWindow(), MetricsWindow()
    for _ in range(100):
        stable.record(True, 100.0, 1.0)
        candidate.record(True, 110.0, 1.0)
    report = compare_ab(stable, candidate, GateThresholds())
    assert not report["breached"]
    assert report["stable"]["error_rate"] == 0.0
    print("PASS a b baseline comparison")

    d = fresh(); d.start(10)
    feed(d, "stable", 100)
    feed(d, "candidate", 90); feed(d, "candidate", 10, ok=False)
    report = d.evaluate()
    assert "error_rate" in report["breaches"]
    print("PASS metric gate error rate breach")

    d = fresh(); d.start(10)
    feed(d, "stable", 100)
    feed(d, "candidate", 100, latency=900.0)
    report = d.evaluate()
    assert "p95_latency" in report["breaches"]
    print("PASS metric gate latency breach")

    d = fresh(); d.start(10)
    feed(d, "stable", 100, business=1.0)
    feed(d, "candidate", 100, business=0.5)
    report = d.evaluate()
    assert "business_metric" in report["breaches"]
    print("PASS metric gate business metric breach")

    d = fresh(); d.start(25)
    feed(d, "stable", 100)
    feed(d, "candidate", 50, ok=False)
    report = d.evaluate()
    assert report["rolled_back"] is True
    assert d.current_version == "stable-v1"
    assert d.candidate_percent == 0
    print("PASS auto rollback on breach exact stable")

    d = fresh(); d.start(50)
    ok, reason = d.promote()
    assert ok is False and d.candidate_percent == 50
    print("PASS approval gate blocks promotion")

    ok, reason = d.promote(approved_by="billy-fouts")
    assert ok is True and d.candidate_percent == 100
    assert d.current_version == "candidate-v2"
    print("PASS promotion with approval")

    assert d.audit.verify()
    print("PASS audit hash chain verifies")

    d.audit.entries[0]["event"] = "tampered"
    assert not d.audit.verify()
    print("PASS audit tamper detected")

    d = fresh(); d.start(10)
    assert d.rollback("manual") == "stable-v1"
    assert d.rollback_manager.exact_rollback("stable-v1")
    print("PASS exact rollback")

    print("ALL TESTS RAN CLEAN")


if __name__ == "__main__":
    main()
