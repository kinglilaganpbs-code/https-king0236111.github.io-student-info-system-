from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Any, Dict


ISO_FORMAT = "%Y-%m-%dT%H:%M:%S.%fZ"


def _now_iso() -> str:
    return datetime.utcnow().strftime(ISO_FORMAT)


@dataclass
class Student:
    student_id: str
    name: str
    age: int
    grade: str
    email: str
    created_at: str = field(default_factory=_now_iso)
    updated_at: str = field(default_factory=_now_iso)

    def validate(self) -> None:
        if not self.student_id or not isinstance(self.student_id, str):
            raise ValueError("student_id must be a non-empty string")
        if not self.name or not isinstance(self.name, str):
            raise ValueError("name must be a non-empty string")
        if not isinstance(self.age, int) or self.age <= 0:
            raise ValueError("age must be a positive integer")
        if not self.grade or not isinstance(self.grade, str):
            raise ValueError("grade must be a non-empty string")
        if "@" not in self.email:
            raise ValueError("email must be a valid email address")

    def to_dict(self) -> Dict[str, Any]:
        return {
            "student_id": self.student_id,
            "name": self.name,
            "age": self.age,
            "grade": self.grade,
            "email": self.email,
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }

    @staticmethod
    def from_dict(data: Dict[str, Any]) -> "Student":
        student = Student(
            student_id=str(data.get("student_id", "")).strip(),
            name=str(data.get("name", "")).strip(),
            age=int(data.get("age", 0)),
            grade=str(data.get("grade", "")).strip(),
            email=str(data.get("email", "")).strip(),
            created_at=str(data.get("created_at", _now_iso())),
            updated_at=str(data.get("updated_at", _now_iso())),
        )
        student.validate()
        return student

    def touch(self) -> None:
        self.updated_at = _now_iso()


