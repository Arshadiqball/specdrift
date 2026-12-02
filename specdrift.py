"""specdrift — fail when the world no longer matches the spec."""
from __future__ import annotations


def evaluate(checks: list[dict], world: dict) -> list[str]:
    if not checks:
        raise ValueError("checks required")
    failed = []
    seen = set()
    for check in checks:
        ident = str(check.get("id", "")).strip()
        key = str(check.get("key", "")).strip()
        if not ident or not key:
            raise ValueError("id and key required")
        if ident in seen:
            raise ValueError("duplicate check id")
        seen.add(ident)
        if world.get(key) != check.get("equals"):
            failed.append(ident)
    return failed


def assert_in_sync(checks: list[dict], world: dict) -> None:
    failed = evaluate(checks, world)
    if failed:
        raise RuntimeError("drift: " + ", ".join(failed))
