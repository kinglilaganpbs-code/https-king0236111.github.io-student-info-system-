from __future__ import annotations

import json
import os
import xml.etree.ElementTree as ET
from typing import Any, Dict, List, Protocol


class Storage(Protocol):
    def read_all(self) -> List[Dict[str, Any]]: ...
    def write_all(self, records: List[Dict[str, Any]]) -> None: ...


class JsonStorage:
    def __init__(self, path: str) -> None:
        self.path = path
        os.makedirs(os.path.dirname(self.path), exist_ok=True)
        if not os.path.exists(self.path):
            with open(self.path, "w", encoding="utf-8") as f:
                json.dump([], f)

    def read_all(self) -> List[Dict[str, Any]]:
        with open(self.path, "r", encoding="utf-8") as f:
            data = json.load(f)
        return list(data)

    def write_all(self, records: List[Dict[str, Any]]) -> None:
        with open(self.path, "w", encoding="utf-8") as f:
            json.dump(records, f, ensure_ascii=False, indent=2)


class XmlStorage:
    def __init__(self, path: str) -> None:
        self.path = path
        os.makedirs(os.path.dirname(self.path), exist_ok=True)
        if not os.path.exists(self.path):
            root = ET.Element("students")
            tree = ET.ElementTree(root)
            tree.write(self.path, encoding="utf-8", xml_declaration=True)

    def read_all(self) -> List[Dict[str, Any]]:
        tree = ET.parse(self.path)
        root = tree.getroot()
        records: List[Dict[str, Any]] = []
        for e in root.findall("student"):
            record: Dict[str, Any] = {child.tag: child.text for child in list(e)}
            # Cast numeric fields if present
            if "age" in record and record["age"] is not None:
                try:
                    record["age"] = int(record["age"])  # type: ignore[assignment]
                except Exception:
                    pass
            records.append(record)
        return records

    def write_all(self, records: List[Dict[str, Any]]) -> None:
        root = ET.Element("students")
        for rec in records:
            s_el = ET.SubElement(root, "student")
            for k, v in rec.items():
                child = ET.SubElement(s_el, str(k))
                child.text = "" if v is None else str(v)
        tree = ET.ElementTree(root)
        tree.write(self.path, encoding="utf-8", xml_declaration=True)


def create_storage(config: Dict[str, Any]) -> Storage:
    storage_cfg = config.get("storage", {})
    type_name = str(storage_cfg.get("type", "json")).lower()
    if type_name == "json":
        return JsonStorage(storage_cfg.get("json_path", "data/students.json"))
    if type_name == "xml":
        return XmlStorage(storage_cfg.get("xml_path", "data/students.xml"))
    raise ValueError(f"Unsupported storage type: {type_name}")


