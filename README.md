# Canary Deployment by Billy Fouts

Bounded canary deployment with A/B baseline comparison, automatic
rollback on metric breach, a human approval gate before 100%
promotion, and a hash-chained audit log. Pure Python, no network.

Run `python3 canary.py` for the demo and `python3 test_canary.py`
for the proof suite (PASS lines + ALL TESTS RAN CLEAN).

## Proof — L26 100%

Creator: Billy Fouts.

- App: https://blueisbetta.github.io/idirector/ — iDIRECTOR v2.49 · b20261212-l26, Licensed · Studio & Command, Brain Active · NVIDIA, no price shown, Decisions 0.
- Source: https://github.com/BlueIsBetta/idirector — commit `018490f` on `main`.
- Run date: 2026-12-12 (America/Chicago).
- Order: “Plan approved. Build now. Build canary deployment Ladder L26.”
- Result: direct Finn build APPROVED / RAN CLEAN; Operator approved on evidence (all checks passed). Board: 0 queued · 0 working · 5 blocked · 70 done.
- Provider receipt: nvidia · nvidia/nemotron-3.5-lightning-30b-a3b · fallback: no · 12502ms · 2848 chars · 2026-12-12T22:07:13.214Z.
- Director verdict: “APPROVED by Operator (all checks passed)” — exactly six-file canary deployment skeleton; entry `canary.py`; bounded rollout steps and metric gate (error rate, p95 latency, business metric); A/B baseline comparison, auto rollback on breach to exact stable, exact rollback, never 100% without approval, no shell/network; `test_canary.py` PASS lines + ALL TESTS RAN CLEAN.
- Tests: bounded rollout steps; routing split exact; a b baseline comparison; metric gate error rate breach; metric gate latency breach; metric gate business metric breach; auto rollback on breach exact stable; approval gate blocks promotion; promotion with approval; audit hash chain verifies; audit tamper detected; exact rollback; ALL TESTS RAN CLEAN.
- Artifact: `canary-deployment`, Python, entry `canary.py`, 6 files. Downloaded from the app (13 KB).
- Bundle digest: `7e5f0300e8eaaf72eb9b5a8caaf62de9e519968aadf2a757397a4df6df76c0cb`

### Delivered manifest

| File | Bytes | SHA-256 |
| --- | ---: | --- |
| `README.md` | 428 | `c9677d14fb85769a7f797f43d133475bb1364788b73382ff1a46545ffb644ccc` |
| `canary.py` | 3237 | `e434f4c4f39498d6a5005739eeb9095540874c8fa1f7564a2e6ac1528b23a860` |
| `gate.py` | 949 | `22df50a271b84e520841103bc5b564aeb46b59b11b87fa204b127763cf5d1df4` |
| `metrics.py` | 2439 | `3c2c92e9e62c23f6192fbf0b28cbd0d90f3d75ab47f3bf7e38aacc255d2b0c04` |
| `rollback.py` | 1172 | `d3b0a993fabc50302fda916a960d69a7f4fb0ace47375d93b47c1eea2f48a251` |
| `test_canary.py` | 2848 | `55e0a6234f716d972e1215fd7f41990909723e080c7a8c20c1b3e43b7a069ff` |

This README reproduces the delivered README text and adds this proof section, so its repo bytes/hash differ from the delivered manifest above. The other five files are published exactly as delivered, including the delivered final line of `canary.py`.
