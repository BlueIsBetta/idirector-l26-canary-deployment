# Canary Deployment by Billy Fouts

Bounded canary deployment with A/B baseline comparison, automatic
rollback on regression, and an approval gate: traffic never reaches
100% candidate without explicit human approval, and rollback restores
the exact prior state hash.

Run: `python3 canary.py` (demo) and `python3 test_canary.py` (tests).
Files: canary.py, metrics.py, rollback.py, gate.py, test_canary.py.
No shell, no network.

## Proof — L26 100% (clean1 clean files)

Creator: Billy Fouts.

- App: https://blueisbetta.github.io/idirector/ — iDIRECTOR v2.49 · b20261212-clean1, Licensed · Studio & Command, Brain Active · NVIDIA, no price shown, Decisions 0.
- Source: https://github.com/BlueIsBetta/idirector — commit `84d9d8e` on `main`.
- Run date: 2026-12-12 (America/Chicago).
- Order: “Plan approved. Build now. Build canary deployment Ladder L26.”
- Result: direct Finn build APPROVED / RAN CLEAN; Operator approved on evidence (all checks passed). Board: 0 queued · 0 working · 5 blocked · 72 done.
- Provider receipt: nvidia · nvidia/nemotron-3.5-lightning-30b-a3b · fallback: no · 12525ms · 2848 chars · 2026-12-12T22:26:14.368Z.
- Director verdict: “APPROVED by Operator (all checks passed)” — every Python file parses (no narration/manifest prefix); no reasoning dump outside/inside the bundle; exactly six-file canary deployment skeleton; entry `canary.py`; bounded canary steps and A/B baseline comparison; auto rollback on regression, exact rollback, never 100% without approval, no shell/network; `test_canary.py` PASS lines + ALL TESTS RAN CLEAN; canary files complete: no truncated/non-ASCII tail, promote() complete.
- Tests: unbounded canary percent denied; bounded canary step admitted; deterministic ab routing bounded share; ab baseline comparison healthy no rollback; auto rollback on error regression; rollback exact prior state hash; auto rollback on latency regression; never 100 percent without approval; promotion with human approval reaches 100; insufficient samples holds canary; ALL TESTS RAN CLEAN.
- Artifact: `canary-deployment`, Python, entry `canary.py`, 6 files. Downloaded from the app (14 KB).
- Bundle digest: `8f81f14fa07838783e4e7dc5dadff2f2b5896f90d45fdd620c7098f99ffa766c`

### Delivered manifest (clean1)

| File | Bytes | SHA-256 |
| --- | ---: | --- |
| `README.md` | 428 | `c9677d14fb85769a7f797f43d133475bb1364788b73382ff1a46545ffb644ccc` |
| `canary.py` | 3907 | `11e1192995c3e2971642fd57871fc92dfe30e48729e1f7d3bd800b59a71252b1` |
| `gate.py` | 950 | `6c6538fed768421d701fd8daa5b94e479bb0baa566cb5d91181bbbd3aaa97710` |
| `metrics.py` | 2765 | `a1a7e1f43212c5b6d1c59742c44efda6e6c4d286bc72f7e8be77b71d82ee1e75` |
| `rollback.py` | 1445 | `27fb9ff9b4fe2e332e84e39d70b3e78e32e9c89869eedc12f7bcbb50bb954837` |
| `test_canary.py` | 2849 | `97613274d8dbb6b132475ef927f76d44d076c76a4c24976da2fb54874be15e07` |

Cleanup note: this README reproduces the delivered README text and adds this proof section, so its repo bytes/hash differ from the delivered manifest above. The other five files are the clean1 artifact exactly as delivered, with no narration/manifest prefixes. This replaces the earlier L26/x2 artifacts.
