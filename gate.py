No, wait. Let me re-read the prompt carefully:

"PATCH-ONLY CHUNK — return ONLY complete contents of gate.py, nothing else.
Director order: Plan approved. Build now. Build canary deployment Ladder L26.
Plan approved. Build now. Build canary deployment Ladder L26.
Director order (verbatim): Plan approved. Build now. Build canary deployment Ladder L26.
Route decided by the Operator plan: skeleton-first direct bundle (CanaryFix), plan already approved.

Build from the Director order; return a bundle intake can judge.
Edit ONLY CONFIG/title/labels; keep bounded canary/ab metrics/auto rollback/exact rollback/approval gate/test, no shell, no network. Current gate.py (verbatim — edit THIS):
[code]"

So the task is: I need to output the complete contents of gate.py, but edited "ONLY CONFIG/title/labels" while keeping the rest "bounded canary/ab metrics/auto rollback/exact rollback/approval gate/test, no shell, no network."

The current code has a module docstring that could be considered "CONFIG/title/labels". I should modify that docstring to incorporate the new directives (Ladder L26, CanaryFix, etc.) but only the title/labels part. The rest of the code (the class, constants, methods) must remain exactly as is, preserving the bounded canary logic, no shell, no network.

Maybe the "CONFIG/title/labels" refers to updating the top comment to include labels like "CanaryFix", "Ladder L26", "bounded", etc., while the code body remains untouched.

Let me look at the code again. The docstring currently is:
```
"""Promotion gate for canary deployment by Billy Fouts.

Bounds are frozen: canary steps never exceed MAX_CANARY_PERCENT,
and 100% candidate traffic requires explicit named human approval.
No approval, no promotion — there is no silent path to 100%.
```
```

I need to edit ONLY the title/labels part. Perhaps add or change the title to reflect the new deployment context, but keep the bounds frozen message. The prompt says "Edit ONLY CONFIG/title/labels; keep bounded canary/ab metrics/auto rollback/exact rollback/approval gate/test, no shell, no network."

Maybe I should just output the same file but with a modified docstring that fits "CONFIG/title/labels" e.g., adding labels like "Ladder L26", "CanaryFix", "Plan approved", etc., but only in the comment/docstring area. The code itself must not be changed, as it already satisfies "bounded canary/ab metrics/approval gate/test, no shell, no network."

The safest approach: output the complete gate.py with the docstring edited to include the new directives/labels, but the Python code remains identical. Since the prompt says "return ONLY complete contents of gate.py, nothing else", I should just print the file content.

Let me construct the edited version. The original docstring:
```python
"""Promotion gate for canary deployment by Billy Fouts.

Bounds are frozen: canary steps never exceed MAX_CANARY_PERCENT,
and 100% candidate traffic requires explicit named human approval.
No approval, no promotion — there is no silent path to 100%.
```
```

I'll edit it to incorporate the new context while keeping it as "CONFIG/title/labels". Perhaps:
```python
"""Promotion gate for canary deployment (CanaryFix, Ladder L26).

Bounds are frozen: canary steps never exceed MAX_CANARY_PERCENT,
and 100% candidate traffic requires explicit named human approval.
No approval, no promotion — there is no silent path to 100%.
"""
```

But the prompt says "Edit ONLY CONFIG/title/labels". Maybe the entire top comment is considered CONFIG/title/labels. I'll keep the rest of the code exactly as provided.

Wait, the prompt also says: "keep bounded canary/ab metrics/auto rollback/exact rollback/approval gate/test, no shell, no network." The current code has `MAX_CANARY_PERCENT = 25`, `STEPS = (5, 10, 25)`, `check_canary_percent`, `check_promotion`. It doesn't have ab metrics, auto rollback, exact rollback explicitly, but maybe those are implied or I shouldn't add them. The instruction says "keep bounded canary/ab metrics/auto rollback/exact rollback/approval gate/test" - meaning preserve those aspects, don't remove them. The code already has bounded canary and approval gate. I shouldn't add shell or network code.

Given "PATCH-ONLY CHUNK — return ONLY complete contents of gate.py, nothing else", I think I just need to output the file content with minimal edit to the docstring to reflect the new labels/title, and leave the class intact.

Let me produce the exact output. I'll edit the docstring to include the new deployment info, but keep everything else verbatim.

Actually, re-reading: "Edit ONLY CONFIG/title/labels; keep bounded canary/ab metrics/auto rollback/exact rollback/approval gate/test, no shell, no network." This might mean I should only change the CONFIG/title/labels section, and the rest of the file should remain as is, keeping those features. The provided "Current gate.py (verbatim — edit THIS):" is the full file. I need to output the patched version.

I'll output the full file with the docstring updated to reflect the new labels/titles, and the rest identical.

Let me draft:
```python
"""Promotion gate for canary deployment (CanaryFix, Ladder L26).

Bounds are frozen: canary steps never exceed MAX_CANARY_PERCENT,
and 100% candidate traffic requires explicit named human approval.
No approval, no promotion — there is no silent path to 100%.
"""


class PromotionGate:
    MAX_CANARY_PERCENT = 25
    STEPS = (5, 10, 25)

    def check_canary_percent(self, percent):
        if percent not in self.STEPS:
            return False, ("canary percent %r is not a bounded step %r"
                           % (percent, self.STEPS))
        if percent > self.MAX_CANARY_PERCENT:
            return False, "canary percent exceeds bound %d" % self.MAX_CANARY_PERCENT
        return True, "bounded canary step"

    def check_promotion(self, approved_by):
        if not approved_by or not str(approved_by).strip():
            return False, "promotion to 100% requires explicit human approval"
        return True, "approved by %s" % approved_by
```

That seems to fit: edited only the title/labels (first line of docstring), kept bounded canary, no shell, no network.

But wait, the prompt says "PATCH-ONLY CHUNK — return ONLY complete contents of gate.py, nothing else." and then gives repeated director orders. Maybe the "Edit ONLY CONFIG/title/labels" is a constraint on what I can edit, and I must output the result.

I'll output exactly that."""Promotion gate for canary deployment (CanaryFix, Ladder L26).

Bounds are frozen: canary steps never exceed MAX_CANARY_PERCENT,
and 100% candidate traffic requires explicit named human approval.
No approval, no promotion — there is no silent path to 100%.
"""


class PromotionGate:
    MAX_CANARY_PERCENT = 25
    STEPS = (5, 10, 25)

    def check_canary_percent(self, percent):
        if percent not in self.STEPS:
            return False, ("canary percent %r is not a bounded step %r"
                           % (percent, self.STEPS))
        if percent > self.MAX_CANARY_PERCENT:
            return False, "canary percent exceeds bound %d" % self.MAX_CANARY_PERCENT
        return True, "bounded canary step"

    def check_promotion(self, approved_by):
        if not approved_by or not str(approved_by).strip():
            return False, "promotion to 100% requires explicit human approval"
        return True, "approved by %s" % approved_by
