"""Validate generated healthcare CSV files and their key relationships.

Run after generate_sample_data.py:
    python src/validate_data.py
The script exits with status 1 when any validation fails.
"""
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "sample"


def load_csv(file_name):
    path = DATA / file_name
    if not path.exists():
        raise FileNotFoundError(f"Missing {path}. Run generate_sample_data.py first.")
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def unique_keys(rows, key, label, errors):
    values = [row[key] for row in rows]
    if any(not value for value in values):
        errors.append(f"{label}: blank {key} found")
    if len(values) != len(set(values)):
        errors.append(f"{label}: duplicate {key} found")


def main():
    errors = []
    patients = load_csv("patients.csv")
    doctors = load_csv("doctors.csv")
    appointments = load_csv("appointments.csv")
    admissions = load_csv("admissions.csv")
    billing = load_csv("billing.csv")

    unique_keys(patients, "patient_id", "patients", errors)
    unique_keys(doctors, "doctor_id", "doctors", errors)
    unique_keys(appointments, "appointment_id", "appointments", errors)
    unique_keys(admissions, "admission_id", "admissions", errors)
    unique_keys(billing, "bill_id", "billing", errors)

    patient_ids = {r["patient_id"] for r in patients}
    doctor_ids = {r["doctor_id"] for r in doctors}
    admission_by_id = {r["admission_id"]: r for r in admissions}

    for row in appointments:
        if row["patient_id"] not in patient_ids:
            errors.append(f"Appointment {row['appointment_id']}: unknown patient")
        if row["doctor_id"] not in doctor_ids:
            errors.append(f"Appointment {row['appointment_id']}: unknown doctor")
        if row["status"] not in {"Completed", "Cancelled", "No-show"}:
            errors.append(f"Appointment {row['appointment_id']}: invalid status")

    for row in admissions:
        if row["patient_id"] not in patient_ids:
            errors.append(f"Admission {row['admission_id']}: unknown patient")
        if int(row["length_of_stay_days"]) <= 0:
            errors.append(f"Admission {row['admission_id']}: stay must be positive")
        if row["discharge_date"] < row["admission_date"]:
            errors.append(f"Admission {row['admission_id']}: discharge before admission")

    for row in billing:
        if row["patient_id"] not in patient_ids:
            errors.append(f"Bill {row['bill_id']}: unknown patient")
        if row["admission_id"]:
            admission = admission_by_id.get(row["admission_id"])
            if admission is None:
                errors.append(f"Bill {row['bill_id']}: unknown admission")
            elif admission["patient_id"] != row["patient_id"]:
                errors.append(f"Bill {row['bill_id']}: patient does not match admission")
        if float(row["amount"]) < 0:
            errors.append(f"Bill {row['bill_id']}: negative amount")

    counts = {
        "patients": len(patients), "doctors": len(doctors),
        "appointments": len(appointments), "admissions": len(admissions),
        "billing": len(billing),
    }
    print("Source row counts:")
    for name, count in counts.items():
        print(f"  {name}: {count}")

    if errors:
        print(f"\nFAILED: {len(errors)} data-quality issue(s)")
        for error in errors:
            print(f" - {error}")
        return 1

    print("\nPASSED: required keys, relationships, statuses and numeric checks are valid.")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except FileNotFoundError as exc:
        print(f"ERROR: {exc}")
        sys.exit(1)
