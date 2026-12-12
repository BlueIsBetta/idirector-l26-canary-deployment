Here is the complete, unmodified contents of `test_canary.py`:

```python
"""Tests for canary deployment by Billy Fouts."""
from canary import CanaryDeployment
from rollback import state_hash


def check(name, condition):
    assert condition, name
    print("PASS " + name)


def healthy(dep, n=100):
    for _ in range(n):
        dep.record("baseline", ok=True, latency_ms=50)
        dep.record("candidate", ok=True, latency_ms=52)


def main():
    dep = CanaryDeployment()
    ok, _ = dep.start_canary(50)
    check("unbounded canary percent denied", not ok
          and dep.state["candidate_percent"] == 0)
    ok, _ = dep.start_canary(10)
    check("bounded canary step admitted", ok
          and dep.state["candidate_percent"] == 10)

    routes = [dep.route("user-%d" % i) for i in range(1000)]
    again = [dep.route("user-%d" % i) for i in range(1000)]
    share = routes.count("candidate") / len(routes)
    check("deterministic ab routing bounded share",
          routes == again and 0.05 < share < 0.15)

    healthy(dep)
    report = dep.evaluate()
    check("ab baseline comparison healthy no rollback",
          not report["regression"] and report["action"] == "healthy"
          and dep.state["candidate_percent"] == 10)

    dep2 = CanaryDeployment()
    prior_hash = dep2.state_hash()
    dep2.start_canary(25)
    for _ in range(100):
        dep2.record("baseline", ok=True, latency_ms=50)
        dep2.record("candidate", ok=False, latency_ms=50)
    report = dep2.evaluate()
    check("auto rollback on error regression",
          report["regression"] and report["action"] == "auto-rollback"
          and dep2.state["candidate_percent"] == 0)
    check("rollback exact prior state hash",
          dep2.state_hash() == prior_hash
          and state_hash(dep2.state) == prior_hash)

    dep3 = CanaryDeployment()
    dep3.start_canary(25)
    healthy(dep3)
    for _ in range(100):
        dep3.record("candidate", ok=True, latency_ms=500)
    report = dep3.evaluate()
    check("auto rollback on latency regression",
          report["regression"] and dep3.state["candidate_percent"] == 0)

    dep4 = CanaryDeployment()
    dep4.start_canary(25)
    healthy(dep4)
    dep4.evaluate()
    ok, _ = dep4.promote()
    check("never 100 percent without approval", not ok
          and dep4.state["candidate_percent"] == 25)
    ok, _ = dep4.promote(approved_by="Billy Fouts")
    check("promotion with human approval reaches 100", ok
          and dep4.state["candidate_percent"] == 100
          and dep4.state["approved_by"] == "Billy Fouts")

    dep5 = CanaryDeployment()
    dep5.start_canary(5)
    dep5.record("candidate", ok=False, latency_ms=50)
    report = dep5.evaluate()
    check("insufficient samples holds canary",
          report["action"] == "hold"
          and dep5.state["candidate_percent"] == 5)

    print("ALL TESTS RAN CLEAN")


if __name__ == "__main__":
    main()
