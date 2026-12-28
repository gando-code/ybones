"""Bounded offline research gates. No traffic-control or authorization API."""

import hashlib
import hmac
import json
import re
from dataclasses import dataclass

LIMIT = 10**12
MAX_STEPS = 4096
MAX_RECEIPT = 8192
HEX = re.compile(r"[a-f0-9]{64}")
ID = re.compile(r"[A-Za-z0-9_.:-]{1,128}")


def quantity(value: int) -> int:
    """Validate exact, nonnegative, bounded integer quantities."""
    if type(value) is not int or not 0 <= value <= LIMIT:
        raise ValueError("expected bounded nonnegative integer")
    return value


def shared_sink(demand: tuple[int, int], local: tuple[int, int],
                shared: int, reserve: int = 0) -> bool:
    """Two loads, two dedicated sinks, one common sink; same energy unit."""
    if type(demand) is not tuple or type(local) is not tuple:
        raise ValueError("expected tuple")
    if len(demand) != 2 or len(local) != 2:
        raise ValueError("expected two loads and two dedicated capacities")
    a, b = map(quantity, demand)
    x, y = map(quantity, local)
    shared, reserve = map(quantity, (shared, reserve))
    if reserve > shared:
        raise ValueError("reserve exceeds shared capacity")
    return max(0, a - x) + max(0, b - y) <= shared - reserve


def thermal_peak(loads: tuple[int, ...], cooling: tuple[int, ...],
                 initial: int = 0) -> int:
    """Exact lumped energy model: load precedes cooling within each step."""
    if type(loads) is not tuple or type(cooling) is not tuple:
        raise ValueError("expected tuple")
    if not 1 <= len(loads) == len(cooling) <= MAX_STEPS:
        raise ValueError("invalid history length")
    state = peak = quantity(initial)
    for load, cool in zip(loads, cooling, strict=True):
        state += quantity(load)
        peak = max(peak, state)
        state = max(0, state - quantity(cool))
    return peak


def interval_gate(before: tuple[int, int], after: tuple[int, int]) -> str:
    """Independent uncertainty intervals: prove nonincrease or harm, else review."""
    if type(before) is not tuple or type(after) is not tuple:
        raise ValueError("expected tuple")
    if len(before) != 2 or len(after) != 2:
        raise ValueError("expected two bounds")
    a, b = map(quantity, before)
    c, d = map(quantity, after)
    if a > b or c > d:
        raise ValueError("inverted bounds")
    if d <= a:
        return "BOUNDED_NONINCREASE"
    if c > b:
        return "BOUNDED_INCREASE"
    return "INDETERMINATE"


@dataclass(frozen=True)
class Context:
    scope: str
    revision: str
    subject_sha256: str
    now: int
    revoked_receipts: frozenset[str]


def _unique_object(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError("duplicate JSON key")
        obj[key] = value
    return obj


def _valid_text(value, pattern):
    return type(value) is str and pattern.fullmatch(value) is not None


def receipt_gate(raw: bytes, trusted_digest: str, ctx: Context) -> str:
    """Check pinned receipt content, scope, revision, subject and freshness.

    The digest and context MUST come from an authenticated independent
    source. This function does not authenticate that source, establish
    scientific truth, validate signatures, or authorize operation.
    """
    try:
        if type(raw) is not bytes or len(raw) > MAX_RECEIPT:
            return "REVIEW"
        if not _valid_text(trusted_digest, HEX):
            return "REVIEW"
        if type(ctx) is not Context or type(ctx.revoked_receipts) is not frozenset:
            return "REVIEW"
        if not all(_valid_text(x, HEX) for x in ctx.revoked_receipts):
            return "REVIEW"
        if not all(_valid_text(x, ID) for x in (ctx.scope, ctx.revision)):
            return "REVIEW"
        if not _valid_text(ctx.subject_sha256, HEX):
            return "REVIEW"
        now = quantity(ctx.now)
        actual = hashlib.sha256(raw).hexdigest()
        if not hmac.compare_digest(actual, trusted_digest):
            return "REVIEW"
        obj = json.loads(raw.decode("utf-8"), object_pairs_hook=_unique_object)
        if type(obj) is not dict or set(obj) != {
            "scope", "revision", "subject_sha256", "issued", "expires"
        }:
            return "REVIEW"
        if actual in ctx.revoked_receipts:
            return "REVOKED"
        if (obj["scope"], obj["revision"], obj["subject_sha256"]) != (
            ctx.scope, ctx.revision, ctx.subject_sha256
        ):
            return "REVIEW"
        issued, expires = map(quantity, (obj["issued"], obj["expires"]))
        if not issued <= now < expires:
            return "REVIEW"
        return "PINNED_RECEIPT_MATCH"
    except (ValueError, TypeError, UnicodeError, RecursionError):
        return "REVIEW"


def review_report(receipt: str, energy_ok: bool, thermal_ok: bool,
                  risk: str) -> dict:
    """Do not turn a narrow evidence verdict into a deployment decision."""
    ready = (
        type(receipt) is str and receipt == "PINNED_RECEIPT_MATCH"
        and energy_ok is True and thermal_ok is True
        and type(risk) is str and risk == "BOUNDED_NONINCREASE"
    )
    return {
        "result": "RESEARCH_REVIEW_CANDIDATE" if ready else "HOLD",
        "deployment_authorized": False,
        "ato_status": "NOT_GRANTED_OR_VERIFIED",
    }
