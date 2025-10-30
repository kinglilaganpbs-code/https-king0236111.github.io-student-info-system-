from __future__ import annotations

import argparse
import json
import logging
from typing import Any, Dict

from src.utils.config import load_config
from src.utils.logger import setup_logging
from src.utils.storage import create_storage
from src.services.student_service import StudentService


def make_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Student Information System CLI")
    sub = parser.add_subparsers(dest="command", required=True)

    p_add = sub.add_parser("add", help="Add a new student")
    p_add.add_argument("--id", required=True, dest="student_id")
    p_add.add_argument("--name", required=True)
    p_add.add_argument("--age", required=True, type=int)
    p_add.add_argument("--grade", required=True)
    p_add.add_argument("--email", required=True)

    p_get = sub.add_parser("get", help="Get a student by id")
    p_get.add_argument("--id", required=True, dest="student_id")

    sub.add_parser("list", help="List all students")

    p_update = sub.add_parser("update", help="Update student fields")
    p_update.add_argument("--id", required=True, dest="student_id")
    p_update.add_argument("--name")
    p_update.add_argument("--age", type=int)
    p_update.add_argument("--grade")
    p_update.add_argument("--email")

    p_delete = sub.add_parser("delete", help="Delete a student by id")
    p_delete.add_argument("--id", required=True, dest="student_id")

    parser.add_argument(
        "--config",
        help="Path to config.json",
        default=None,
    )
    return parser


def main() -> int:
    parser = make_parser()
    args = parser.parse_args()

    config = load_config(args.config)
    setup_logging(config)
    logger = logging.getLogger("cli")
    storage = create_storage(config)
    service = StudentService(storage)

    try:
        if args.command == "add":
            student = service.add_student(
                {
                    "student_id": args.student_id,
                    "name": args.name,
                    "age": args.age,
                    "grade": args.grade,
                    "email": args.email,
                }
            )
            print(json.dumps(student.to_dict(), indent=2))
            return 0

        if args.command == "get":
            student = service.get_student(args.student_id)
            if not student:
                print("Not found")
                return 1
            print(json.dumps(student.to_dict(), indent=2))
            return 0

        if args.command == "list":
            students = [s.to_dict() for s in service.list_students()]
            print(json.dumps(students, indent=2))
            return 0

        if args.command == "update":
            student = service.update_student(
                args.student_id,
                {
                    "name": args.name,
                    "age": args.age,
                    "grade": args.grade,
                    "email": args.email,
                },
            )
            print(json.dumps(student.to_dict(), indent=2))
            return 0

        if args.command == "delete":
            ok = service.delete_student(args.student_id)
            print("Deleted" if ok else "Not found")
            return 0 if ok else 1

        parser.print_help()
        return 2
    except Exception as exc:
        logger = logging.getLogger("cli")
        logger.exception("Command failed: %s", exc)
        print(f"Error: {exc}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())


