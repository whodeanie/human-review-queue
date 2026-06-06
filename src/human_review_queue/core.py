from __future__ import annotations

from dataclasses import dataclass

@dataclass(frozen=True)
class ReviewItem:
    item_id: str
    risk: int
    reason: str
    payload: dict

class ReviewQueue:
    def __init__(self):
        self.items: list[ReviewItem] = []
        self.resolved: dict[str, str] = {}

    def submit(self, item: ReviewItem) -> None:
        self.items.append(item)
        self.items.sort(key=lambda value: value.risk, reverse=True)

    def next(self) -> ReviewItem | None:
        return self.items[0] if self.items else None

    def resolve(self, item_id: str, decision: str) -> None:
        self.items = [item for item in self.items if item.item_id != item_id]
        self.resolved[item_id] = decision
