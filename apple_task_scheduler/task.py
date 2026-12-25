"""A unit of infrastructure work with the other tasks it must wait for."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Task:
    name: str
    duration: int  # minutes
    depends_on: tuple = ()  # names of tasks that must finish first

    def __post_init__(self):
        if not self.name:
            raise ValueError("task needs a name")
        if self.duration <= 0:
            raise ValueError(f"task {self.name} needs a positive duration")
