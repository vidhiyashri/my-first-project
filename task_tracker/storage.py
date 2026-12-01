"""Save and load tasks from a JSON file."""

import json
from pathlib import Path

from .models import Task

DEFAULT_FILE = Path.home() / ".task_tracker.json"


class TaskStore:
    def __init__(self, path: Path = DEFAULT_FILE):
        self.path = Path(path)
        self.tasks: list[Task] = self._load()

    def _load(self) -> list[Task]:
        if not self.path.exists():
            return []
        with self.path.open(encoding="utf-8") as f:
            return [Task.from_dict(item) for item in json.load(f)]

    def save(self) -> None:
        with self.path.open("w", encoding="utf-8") as f:
            json.dump([t.to_dict() for t in self.tasks], f, indent=2)

    def _next_id(self) -> int:
        return max((t.id for t in self.tasks), default=0) + 1

    def add(self, title: str, priority: str = "medium") -> Task:
        task = Task(id=self._next_id(), title=title, priority=priority)
        self.tasks.append(task)
        self.save()
        return task

    def get(self, task_id: int) -> Task:
        for task in self.tasks:
            if task.id == task_id:
                return task
        raise KeyError(f"No task with id {task_id}")

    def complete(self, task_id: int) -> Task:
        task = self.get(task_id)
        task.done = True
        self.save()
        return task

    def delete(self, task_id: int) -> Task:
        task = self.get(task_id)
        self.tasks.remove(task)
        self.save()
        return task

    def list(self, show_done: bool = True) -> list[Task]:
        return [t for t in self.tasks if show_done or not t.done]
