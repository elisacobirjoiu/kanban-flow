"""Clasa Task și stările posibile (TODO, IN_PROGRESS, DONE)."""
from dataclasses import dataclass
from enum import Enum


class Status(str, Enum):
    """Starea unei sarcini; valorile sunt cele din baza de date."""

    TODO = "TODO"
    IN_PROGRESS = "IN_PROGRESS"
    DONE = "DONE"


STATUS_LABELS = {
    Status.TODO: "De făcut",
    Status.IN_PROGRESS: "În lucru",
    Status.DONE: "Finalizat",
}

PRIORITY_LABELS = {1: "Low", 2: "Medium", 3: "High"}


@dataclass
class Task:
    """O sarcină de pe tablă."""

    id: int
    title: str
    description: str
    assignee: str
    priority: int  # 1 = Low, 2 = Medium, 3 = High
    status: Status
    created_at: str  # format ISO

    @classmethod
    def from_row(cls, row: tuple) -> "Task":
        """Construiește o sarcină dintr-un rând returnat de baza de date."""
        return cls(row[0], row[1], row[2], row[3], row[4], Status(row[5]), row[6])