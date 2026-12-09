"""Basic automated tests for generated synthetic healthcare source files."""
import csv
import subprocess
import sys
import unittest
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[1]
DATA = PROJECT / "data" / "sample"


class HealthcareDataTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        subprocess.run(
            [sys.executable, str(PROJECT / "src" / "generate_sample_data.py")],
            check=True,
        )

    def read_rows(self, name):
        with (DATA / name).open(newline="", encoding="utf-8") as handle:
            return list(csv.DictReader(handle))

    def test_expected_row_counts(self):
        self.assertEqual(len(self.read_rows("patients.csv")), 500)
        self.assertEqual(len(self.read_rows("doctors.csv")), 25)
        self.assertEqual(len(self.read_rows("appointments.csv")), 2000)
        self.assertEqual(len(self.read_rows("admissions.csv")), 400)
        self.assertEqual(len(self.read_rows("billing.csv")), 500)

    def test_primary_keys_are_unique(self):
        for name, key in [
            ("patients.csv", "patient_id"), ("doctors.csv", "doctor_id"),
            ("appointments.csv", "appointment_id"), ("admissions.csv", "admission_id"),
            ("billing.csv", "bill_id"),
        ]:
            values = [row[key] for row in self.read_rows(name)]
            self.assertEqual(len(values), len(set(values)), name)

    def test_foreign_keys_are_valid(self):
        patients = {r["patient_id"] for r in self.read_rows("patients.csv")}
        doctors = {r["doctor_id"] for r in self.read_rows("doctors.csv")}
        admissions = {r["admission_id"]: r for r in self.read_rows("admissions.csv")}
        for row in self.read_rows("appointments.csv"):
            self.assertIn(row["patient_id"], patients)
            self.assertIn(row["doctor_id"], doctors)
        for row in self.read_rows("admissions.csv"):
            self.assertIn(row["patient_id"], patients)
        for row in self.read_rows("billing.csv"):
            self.assertIn(row["patient_id"], patients)
            if row["admission_id"]:
                self.assertIn(row["admission_id"], admissions)
                self.assertEqual(admissions[row["admission_id"]]["patient_id"], row["patient_id"])


if __name__ == "__main__":
    unittest.main()
