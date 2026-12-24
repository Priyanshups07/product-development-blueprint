from dataclasses import dataclass
from typing import Tuple


@dataclass(frozen=True)
class Task:
    """Immutable task item."""
    id: int
    title: str
    completed: bool = False


class TaskList:
    """Immutable task list core for Phase 05 verification."""

    def __init__(self, tasks: Tuple[Task, ...] = ()) -> None:
        self._tasks: Tuple[Task, ...] = tuple(tasks)

    @property
    def tasks(self) -> Tuple[Task, ...]:
        return self._tasks

    def add(self, title: str) -> "TaskList":
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Task title must be a non-empty string.")
        next_id = (self._tasks[-1].id + 1) if self._tasks else 1
        new_task = Task(id=next_id, title=title.strip(), completed=False)
        return TaskList(self._tasks + (new_task,))

    def complete(self, task_id: int) -> "TaskList":
        if task_id < 0:
            raise ValueError("Task ID cannot be negative.")
        found = False
        updated = []
        for task in self._tasks:
            if task.id == task_id:
                updated.append(Task(id=task.id, title=task.title, completed=True))
                found = True
            else:
                updated.append(task)
        if not found:
            raise KeyError(f"Task ID {task_id} not found.")
        return TaskList(tuple(updated))

    def remaining(self) -> Tuple[Task, ...]:
        return tuple(t for t in self._tasks if not t.completed)
