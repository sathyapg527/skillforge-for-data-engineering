"""Execution and validation for the portal's local SQL and Python labs."""

from __future__ import annotations

import contextlib
import io
import time
import traceback
from typing import Any

from .curriculum import CLASSES
from .database import AcademyDatabase


class LabRunner:
    """Run student code and compare output with the selected class exercise."""

    def __init__(
        self,
        database: AcademyDatabase,
        classes: list[dict[str, Any]] | None = None,
    ) -> None:
        self.database = database
        self.classes = classes if classes is not None else CLASSES
        self._classes_by_id = {lesson["id"]: lesson for lesson in self.classes}

    def run_sql(self, query: str, class_id: str = "") -> dict[str, Any]:
        """Execute one SQL exercise and report whether it matches the answer."""
        cleaned_query = query.strip()
        if not cleaned_query:
            return {"ok": False, "error": "Please enter a SQL query."}

        started_at = time.perf_counter()
        try:
            columns, rows = self.database.execute_read_only(cleaned_query)
            elapsed_ms = round((time.perf_counter() - started_at) * 1000, 2)
            lesson = self._classes_by_id.get(class_id)
            passed = False
            feedback = ""

            if lesson and lesson["practice"]["type"] == "sql":
                _, expected_rows = self.database.execute_read_only(
                    lesson["practice"]["solution"],
                    row_limit=None,
                )
                if rows == expected_rows:
                    passed = True
                    feedback = "Exact match with expected query output!"
                    self.database.save_progress(class_id, practice_passed=True)
                else:
                    feedback = (
                        f"Query ran cleanly, but output has {len(rows)} row(s) "
                        f"vs expected {len(expected_rows)} row(s)."
                    )

            return {
                "ok": True,
                "columns": columns,
                "rows": rows,
                "row_count": len(rows),
                "execution_ms": elapsed_ms,
                "passed": passed,
                "feedback": feedback,
            }
        except Exception as error:
            return {"ok": False, "error": str(error)}

    def run_python(self, code: str, class_id: str = "") -> dict[str, Any]:
        """Run a local Python exercise and compare captured output to its answer."""
        if not code.strip():
            return {"ok": False, "error": "Please enter Python code."}

        output_buffer = io.StringIO()
        namespace: dict[str, Any] = {"__name__": "__main__"}
        started_at = time.perf_counter()
        try:
            with contextlib.redirect_stdout(output_buffer):
                exec(compile(code, "<learner_code>", "exec"), namespace)

            output = output_buffer.getvalue().strip()
            elapsed_ms = round((time.perf_counter() - started_at) * 1000, 2)
            lesson = self._classes_by_id.get(class_id)
            expected = ""
            if lesson and lesson["practice"]["type"] == "python":
                expected = lesson["practice"].get("expected_output", "").strip()

            passed = bool(expected and output == expected)
            feedback = ""
            if passed:
                feedback = "Output matches expected result!"
                self.database.save_progress(class_id, practice_passed=True)
            elif expected:
                feedback = f"Expected output: {expected!r}, got: {output!r}"

            return {
                "ok": True,
                "output": output or "(no stdout output)",
                "execution_ms": elapsed_ms,
                "passed": passed,
                "feedback": feedback,
            }
        except Exception:
            return {
                "ok": False,
                "output": output_buffer.getvalue(),
                "error": traceback.format_exc(limit=3),
            }
