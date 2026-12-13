"""Focused tests for curriculum ordering, persistence, and local labs."""

from __future__ import annotations

import sqlite3
import tempfile
import unittest
from pathlib import Path

from academy.curriculum import CLASSES
from academy.database import AcademyDatabase
from academy.lab_runner import LabRunner
from academy.service import AcademyService


class AcademyTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary_directory = tempfile.TemporaryDirectory()
        data_dir = Path(self.temporary_directory.name) / "data"
        self.database = AcademyDatabase(data_dir)
        self.database.initialize()
        self.lab_runner = LabRunner(self.database, CLASSES)
        self.service = AcademyService(self.database, self.lab_runner, CLASSES)

    def tearDown(self) -> None:
        self.temporary_directory.cleanup()

    def test_curriculum_prerequisites_precede_each_class(self) -> None:
        class_positions = {lesson["id"]: index for index, lesson in enumerate(CLASSES)}
        self.assertEqual(len(class_positions), len(CLASSES))

        for lesson in CLASSES:
            self.assertTrue(lesson["pre_reads"], lesson["id"])
            self.assertTrue(lesson["classroom"]["teaching_steps"], lesson["id"])
            for prerequisite in lesson["prerequisites"]:
                self.assertIn(prerequisite, class_positions)
                self.assertLess(
                    class_positions[prerequisite],
                    class_positions[lesson["id"]],
                )

    def test_new_curriculum_topics_follow_their_prerequisites(self) -> None:
        class_positions = {lesson["id"]: index for index, lesson in enumerate(CLASSES)}
        self.assertLess(
            class_positions["python-numpy-pandas"],
            class_positions["pyspark-dataframes"],
        )
        self.assertLess(
            class_positions["pyspark-dataframes"],
            class_positions["pyspark-performance"],
        )
        self.assertLess(
            class_positions["fabric-foundations"],
            class_positions["fabric-notebooks-delta"],
        )
        self.assertLess(
            class_positions["fabric-notebooks-delta"],
            class_positions["fabric-medallion"],
        )
        self.assertLess(
            class_positions["governance-ownership-lineage"],
            class_positions["governance-master-reference-data"],
        )

        pyspark = CLASSES[class_positions["pyspark-dataframes"]]
        self.assertTrue(any("PySpark DataFrame" in body for body in (
            concept["body"] for concept in pyspark["concepts"]
        )))
        self.assertTrue(any("spark.apache.org" in read["url"] for read in pyspark["pre_reads"]))

        power_bi = CLASSES[class_positions["powerbi-models"]]
        self.assertTrue(any("Direct Lake" in concept["body"] for concept in power_bi["concepts"]))
        self.assertTrue(any("direct-lake-overview" in read["url"] for read in power_bi["pre_reads"]))

    def test_cloud_class_screenshots_include_alt_text_and_learn_sources(self) -> None:
        classes_with_screenshots = 0

        for lesson in self.service.get_curriculum()["classes"]:
            self.assertIsInstance(lesson["screenshots"], list, lesson["id"])
            if not lesson["screenshots"]:
                continue

            classes_with_screenshots += 1
            for screenshot in lesson["screenshots"]:
                with self.subTest(class_id=lesson["id"], title=screenshot["title"]):
                    self.assertTrue(screenshot["alt"].strip())
                    self.assertTrue(screenshot["caption"].strip())
                    self.assertTrue(
                        screenshot["image_url"].startswith(
                            "https://learn.microsoft.com/"
                        )
                    )
                    self.assertTrue(
                        screenshot["source_url"].startswith(
                            "https://learn.microsoft.com/"
                        )
                    )

        self.assertGreater(classes_with_screenshots, 0)

    def test_every_reference_lab_solution_passes(self) -> None:
        for lesson in CLASSES:
            with self.subTest(class_id=lesson["id"]):
                practice = lesson["practice"]
                if practice["type"] == "sql":
                    result = self.lab_runner.run_sql(
                        practice["solution"],
                        lesson["id"],
                    )
                else:
                    result = self.lab_runner.run_python(
                        practice["solution"],
                        lesson["id"],
                    )
                self.assertTrue(result["ok"], result)
                self.assertTrue(result["passed"], result)

    def test_lab_database_rejects_writes(self) -> None:
        with self.assertRaises(sqlite3.OperationalError):
            self.database.execute_read_only("DELETE FROM customers")

    def test_class_completion_rejects_unknown_ids(self) -> None:
        payload, status = self.service.complete_class(
            {"class_id": "not-a-real-class", "quiz_passed": True}
        )
        self.assertEqual(status, 400)
        self.assertFalse(payload["ok"])


if __name__ == "__main__":
    unittest.main()
