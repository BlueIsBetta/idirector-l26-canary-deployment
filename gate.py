"""Human approval gate for canary promotion by Billy Fouts.

100% promotion is never automatic: a named human approver is
required, and every decision is recorded. No approver, no
promotion.
"""


class ApprovalGate:
    def __init__(self, approvers=None):
        self.approvers = set(approvers or [])
        self.decisions = []

    def add_approver(self, name):
        self.approvers.add(name)

    def check_promotion(self, approved_by):
        """(allowed, reason). Anonymous promotion always denied."""
        if not approved_by:
            self.decisions.append((None, False,
                                   "no human approval"))
            return False, "no human approval"
        if self.approvers and approved_by not in self.approvers:
            reason = "approver not authorized: " + str(approved_by)
            self.decisions.append((approved_by, False, reason))
            return False, reason
        self.decisions.append((approved_by, True, "approved"))
        return True, "approved by " + str(approved_by)
