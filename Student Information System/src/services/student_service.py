from __future__ import annotations

import logging
from typing import Any, Dict, List, Optional

from src.models.student import Student
from src.utils.storage import Storage


logger = logging.getLogger(__name__)


class StudentService:
    def __init__(self, storage: Storage) -> None:
        self.storage = storage

    def list_students(self) -> List[Student]:
        raw = self.storage.read_all()
        students = []
        for item in raw:
            try:
                students.append(Student.from_dict(item))
            except Exception as exc:
                logger.error("Skipping invalid record: %s", exc)
        return students

    def get_student(self, student_id: str) -> Optional[Student]:
        for s in self.list_students():
            if s.student_id == student_id:
                return s
        return None

    def add_student(self, data: Dict[str, Any]) -> Student:
        student = Student.from_dict(data)
        if self.get_student(student.student_id):
            raise ValueError(f"Student with id {student.student_id} already exists")
        students = self.list_students()
        students.append(student)
        self._save(students)
        logger.info("Added student %s", student.student_id)
        return student

    def update_student(self, student_id: str, updates: Dict[str, Any]) -> Student:
        students = self.list_students()
        updated: Optional[Student] = None
        for idx, s in enumerate(students):
            if s.student_id == student_id:
                # apply updates
                if "name" in updates and updates["name"] is not None:
                    s.name = str(updates["name"]).strip()
                if "age" in updates and updates["age"] is not None:
                    s.age = int(updates["age"])  # may raise
                if "grade" in updates and updates["grade"] is not None:
                    s.grade = str(updates["grade"]).strip()
                if "email" in updates and updates["email"] is not None:
                    s.email = str(updates["email"]).strip()
                s.validate()
                s.touch()
                students[idx] = s
                updated = s
                break
        if not updated:
            raise ValueError(f"Student with id {student_id} not found")
        self._save(students)
        logger.info("Updated student %s", student_id)
        return updated

    def delete_student(self, student_id: str) -> bool:
        students = self.list_students()
        new_students = [s for s in students if s.student_id != student_id]
        if len(new_students) == len(students):
            return False
        self._save(new_students)
        logger.info("Deleted student %s", student_id)
        return True

    def _save(self, students: List[Student]) -> None:
        payload = [s.to_dict() for s in students]
        self.storage.write_all(payload)


