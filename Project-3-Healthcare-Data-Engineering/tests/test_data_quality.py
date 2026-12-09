"""Unit tests for UCI encounter cleaning rules."""
import unittest
import pandas as pd

from src.prepare_data import clean_encounters


class TestUCIEncounterCleaning(unittest.TestCase):
    def setUp(self):
        self.sample = pd.DataFrame({
            "encounter_id": ["100", "101", "101"],
            "patient_nbr": ["900", "901", "901"],
            "race": ["Caucasian", "?", "AfricanAmerican"],
            "time_in_hospital": ["3", "5", "5"],
            "readmitted": ["NO", "<30", "<30"],
        })

    def test_duplicate_encounter_is_removed(self):
        result = clean_encounters(self.sample)
        self.assertEqual(len(result), 2)
        self.assertEqual(result["encounter_id"].nunique(), 2)

    def test_question_mark_becomes_missing(self):
        result = clean_encounters(self.sample)
        self.assertTrue(pd.isna(result.loc[result["encounter_id"] == "101", "race"].iloc[0]))

    def test_count_column_becomes_numeric(self):
        result = clean_encounters(self.sample)
        self.assertTrue(pd.api.types.is_numeric_dtype(result["time_in_hospital"]))

    def test_repeated_patient_identifier_is_allowed(self):
        result = clean_encounters(self.sample)
        self.assertEqual(result["patient_nbr"].nunique(), 2)
        self.assertEqual(len(result), 2)


if __name__ == "__main__":
    unittest.main()
