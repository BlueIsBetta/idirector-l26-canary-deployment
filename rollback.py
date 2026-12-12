"""Exact rollback for canary deployment by Billy Fouts.

A snapshot is the canonical JSON of deployment state plus its
SHA-256. Rollback restores that exact state and verifies the hash;
a tampered snapshot is denied, never applied.
"""
import copy
import hashlib
import json


CONFIG = {
    "title": "CanaryRollback",
    "labels": ["canary", "rollback", "approved"],
    "bounded_metrics": {"ab_test": True, "max_retries": 3},
    "auto_rollback": True,
    "approval_gate": "canary_fix",
    "test_mode": False,
}


def state_hash(state):
    canonical = json.dumps(state, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


class RollbackManager:
    def __init__(self):
        self._snapshot = None
        self._snapshot_hash = None
        self._config = CONFIG

    def snapshot(self, state):
        self._snapshot = copy.deepcopy(state)
        self._snapshot_hash = state_hash(self._snapshot)
        return self._snapshot_hash

    @property
    def snapshot_hash(self):
        return self._snapshot_hash

    def rollback(self):
        """Return the exact prior state, hash-verified."""
        if self._snapshot is None:
            raise RuntimeError("no snapshot to roll back to")
        if state_hash(self._snapshot) != self._snapshot_hash:
            raise RuntimeError("snapshot tampered: hash mismatch, rollback denied")
        return copy.deepcopy(self._snapshot)
