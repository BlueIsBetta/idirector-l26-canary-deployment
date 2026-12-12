"""Promotion gate for canary deployment by Billy Fouts.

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
