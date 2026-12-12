"""Exact rollback manager for canary deployment by Billy Fouts.

Rollback always restores the exact stable version captured at
start; every rollback is recorded with its reason. There is no
partial rollback state.
"""


class RollbackManager:
    def __init__(self, stable_version):
        self.stable_version = stable_version
        self.current_version = stable_version
        self.history = []

    def deploy_candidate(self, candidate_version):
        self.current_version = candidate_version
        self.history.append(("deploy", candidate_version, ""))
        return self.current_version

    def rollback(self, reason=""):
        """Restore exact stable version; returns it."""
        self.current_version = self.stable_version
        self.history.append(("rollback", self.stable_version,
                             reason))
        return self.current_version

    def exact_rollback(self, expected_stable):
        """True when current state is exactly the stable version."""
        return (self.current_version == expected_stable
                and self.stable_version == expected_stable)
