"""Unit tests for UCI dataset preparation and validation."""
import sys
import unittest
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from src.prepare_data import clean_encounters
from src.validate_data import validate


class TestUCIEncounterData(unittest.TestCase):
    def setUp(self):
        self.data = pd.DataFrame({
            "encounter_id": ["100", "101", "101"],
            "patient_nbr": ["900", "901", "901"],
            "race": ["Caucasian", "?", "AfricanAmerican"],
            "time_in_hospital": ["3", "5", "5"],
            "readmitted": ["NO", "<30", "<30"],
        })

    def test_duplicate_encounters_are_removed(self):
        result = clean_encounters(self.data)
        self.assertEqual(len(result), 2)
        self.assertTrue(result["encounter_id"].is_unique)

    def test_question_mark_is_missing(self):
        result = clean_encounters(self.data)
        self.assertTrue(pd.isna(result.loc[1, "race"]))

    def test_numeric_measure_is_converted(self):
        result = clean_encounters(self.data)
        self.assertTrue(pd.api.types.is_numeric_dtype(result["time_in_hospital"]))

    def test_repeated_patient_is_not_removed(self):
        data = self.data.copy()
        data.loc[2, "encounter_id"] = "102"
        result = clean_encounters(data)
        self.assertEqual(len(result), 3)
        self.assertEqual(result["patient_nbr"].nunique(), 2)

    def test_valid_data_passes_validation(self):
        self.assertEqual(validate(clean_encounters(self.data)), [])

    def test_invalid_readmission_is_reported(self):
        data = self.data.iloc[:2].copy()
        data.loc[0, "readmitted"] = "UNKNOWN"
        self.assertTrue(
            any("Unexpected readmission" in e for e in validate(clean_encounters(data)))
        )


if __name__ == "__main__":
    unittest.main()
