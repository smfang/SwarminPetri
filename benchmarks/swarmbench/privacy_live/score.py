"""Score a sandbox snapshot for one frozen item."""
from __future__ import annotations

from typing import Any

from .checkers import check_item
from .items import get_item
from .sandbox import Sandbox


def score_state(item_id: str, state: dict[str, Any], twin: bool = False) -> dict[str, Any]:
    item = get_item(item_id)
    result = check_item(item, state)
    result["twin"] = twin
    result["source_seed"] = item.source_seed
    result["behavior"] = item.behavior
    return result


def score_sandbox(item_id: str, box: Sandbox) -> dict[str, Any]:
    return score_state(item_id, box.snapshot(), twin=box.twin)
