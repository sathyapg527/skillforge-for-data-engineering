"""Application use cases consumed by the HTTP layer."""

from __future__ import annotations

from typing import Any

from .curriculum import CLASSES
from .database import AcademyDatabase
from .lab_runner import LabRunner


class AcademyService:
    """Coordinate curriculum, persistence, and hands-on lab operations."""

    def __init__(
        self,
        database: AcademyDatabase,
        lab_runner: LabRunner,
        classes: list[dict[str, Any]] | None = None,
    ) -> None:
        self.database = database
        self.lab_runner = lab_runner
        self.classes = classes if classes is not None else CLASSES
        self._classes_by_id = {lesson["id"]: lesson for lesson in self.classes}

    def get_curriculum(self) -> dict[str, Any]:
        """Return ordered class content and the practice database schema."""
        return {
            "classes": self.classes,
            "schema": self.database.get_schema_info(),
        }

    def get_progress(self) -> dict[str, Any]:
        """Return saved class completion."""
        return {"progress": self.database.get_progress()}

    def run_sql(self, body: dict[str, Any]) -> dict[str, Any]:
        """Run a SQL lab request while accepting the previous field name."""
        class_id = body.get("class_id", body.get("skill_id", ""))
        return self.lab_runner.run_sql(body.get("query", ""), class_id)

    def run_python(self, body: dict[str, Any]) -> dict[str, Any]:
        """Run a Python lab request while accepting the previous field name."""
        class_id = body.get("class_id", body.get("skill_id", ""))
        return self.lab_runner.run_python(body.get("code", ""), class_id)

    def complete_class(
        self, body: dict[str, Any]
    ) -> tuple[dict[str, Any], int]:
        """Record a quiz or practice completion for a known class."""
        class_id = body.get("class_id", body.get("skill_id", ""))
        if not isinstance(class_id, str) or class_id not in self._classes_by_id:
            return {"ok": False, "error": "Unknown class"}, 400

        self.database.save_progress(
            class_id,
            practice_passed=body.get("practice_passed"),
            quiz_passed=body.get("quiz_passed"),
        )
        return {"ok": True, **self.get_progress()}, 200

    def reset_progress(self) -> dict[str, Any]:
        """Clear saved progress and return the empty progress payload."""
        self.database.reset_progress()
        return {"ok": True, "progress": {}}
