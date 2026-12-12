# Canary Deployment by Billy Fouts

Bounded canary deployment with A/B baseline comparison, automatic
rollback on regression, and an approval gate: traffic never reaches
100% candidate without explicit human approval, and rollback restores
the exact prior state hash.

Run: `python3 canary.py` (demo) and `python3 test_canary.py` (tests).
Files: canary.py, metrics.py, rollback.py, gate.py, test_canary.py.
No shell, no network.

## Proof — L26 100% (x2 complete files)

Creator: Billy Fouts.

- App: https://blueisbetta.github.io/idirector/ — iDIRECTOR v2.49 · b20261212-l26x2, Licensed · Studio & Command, Brain Active · NVIDIA, no price shown, Decisions 0.
- Source: https://github.com/BlueIsBetta/idirector — commit `9f91211` on `main`.
- Run date: 2026-12-12 (America/Chicago).
- Order: “Plan approved. Build now. Build canary deployment Ladder L26.”
- Result: direct Finn build APPROVED / RAN CLEAN; Operator approved on evidence (all checks passed). Board: 0 queued · 0 working · 5 blocked · 71 done.
- Provider receipt: nvidia · nvidia/nemotron-3.5-lightning-30b-a3b · fallback: no · 11915ms · 2926 chars · 2026-12-12T22:17:43.951Z.
- Director verdict: “APPROVED by Operator (all checks passed)” — exactly six-file canary deployment skeleton; entry `canary.py`; bounded canary steps and A/B baseline comparison; auto rollback on regression, exact rollback, never 100% without approval, no shell/network; `test_canary.py` PASS lines + ALL TESTS RAN CLEAN; canary files complete: no truncated/non-ASCII tail, promote() complete.
- Tests: unbounded canary percent denied; bounded canary step admitted; deterministic ab routing bounded share; ab baseline comparison healthy no rollback; auto rollback on error regression; rollback exact prior state hash; auto rollback on latency regression; never 100 percent without approval; promotion with human approval reaches 100; insufficient samples holds canary; ALL TESTS RAN CLEAN.
- Artifact: `canary-deployment`, Python, entry `canary.py`, 6 files. Downloaded from the app (20 KB).
- Bundle digest: `a59c4f43df7073de0a6fe338bcf44b82cb8b7171e11b0a5af8897a538e33b83c`

### Delivered manifest (x2)

| File | Bytes | SHA-256 |
| --- | ---: | --- |
| `README.md` | 428 | `c9677d14fb85769a7f797f43d133475bb1364788b73382ff1a46545ffb644ccc` |
| `canary.py` | 3906 | `897b08a6657270da0fc42d98ba3a16e68ab2d354676340fae4765fe104bd3c84` |
| `gate.py` | 7433 | `99d062b6d9a8e297ebf7438d504e3bd7c2b4867c21ed54611c4d192697ae4431` |
| `metrics.py` | 2439 | `3c2c92e9e62c23f6192fbf0b28cbd0d90f3d75ab47f3bf7e38aacc255d2b0c04` |
| `rollback.py` | 1157 | `d5b68beb4f1e1cdd20c4253c8c3cecb2fa798e37fb3f0f6e7cdb2017ff460f09` |
| `test_canary.py` | 2922 | `c5bb6584d99f8e74f667449d4cf0e839e7587bf5fda5b81548a4b1b61633e3f3` |

This README reproduces the delivered README text and adds this proof section, so its repo bytes/hash differ from the delivered manifest above. The other five files are updated to the x2 artifact exactly as delivered, including the delivered reasoning preambles in `gate.py` and `test_canary.py`. This replaces the earlier L26 artifact whose `canary.py` ended mid-promote.
