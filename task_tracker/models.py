"""Data model for a single task."""

from dataclasses import dataclass, field, asdict
from datetime import datetime

PRIORITIES = ("low", "medium", "high")


@dataclass
class Task:
    id: int
    title: str
    priority: str = "medium"
    done: bool = False
    created_at: str = field(default_factory=lambda: datetime.now().isoformat(timespec="seconds"))

    def __post_init__(self):
        if not self.title.strip():
            raise ValueError("Task title cannot be empty")
        if self.priority not in PRIORITIES:
            raise ValueError(f"Priority must be one of {PRIORITIES}")

    def to_dict(self) -> dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict) -> "Task":
        return cls(**data)

    def __str__(self) -> str:
        status = "x" if self.done else " "
        return f"[{status}] {self.id:>3}  {self.title}  ({self.priority})"
