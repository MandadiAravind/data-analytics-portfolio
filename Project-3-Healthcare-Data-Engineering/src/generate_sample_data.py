"""Generate reproducible, fictional healthcare operations CSV files.

No real patient or clinical data is used. Run from the project folder:
    python src/generate_sample_data.py
"""
import csv
import random
from datetime import date, timedelta
from pathlib import Path

random.seed(42)
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "sample"
OUT.mkdir(parents=True, exist_ok=True)

CITIES = ["Hyderabad", "Visakhapatnam", "Vijayawada", "Bengaluru", "Chennai"]
DEPARTMENTS = ["Cardiology", "Orthopedics", "Neurology", "General Medicine", "Pediatrics"]
SPECIALTIES = {
    "Cardiology": "Cardiologist", "Orthopedics": "Orthopedic Specialist",
    "Neurology": "Neurologist", "General Medicine": "General Physician",
    "Pediatrics": "Pediatrician",
}
AGE_BANDS = ["0-17", "18-34", "35-49", "50-64", "65+"]
START, END = date(2025, 1, 1), date(2025, 12, 31)


def random_date(start=START, end=END):
    """Return a random date in the inclusive date range."""
    return start + timedelta(days=random.randint(0, (end - start).days))


def write_csv(name, columns, rows):
    """Write dictionaries to a UTF-8 CSV with a stable column order."""
    with (OUT / name).open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns)
        writer.writeheader()
        writer.writerows(rows)
    print(f"{name}: {len(rows)} rows")


def main():
    patients = [{
        "patient_id": f"P{i:04d}", "age_band": random.choice(AGE_BANDS),
        "city": random.choice(CITIES), "registration_date": random_date().isoformat()
    } for i in range(1, 501)]

    doctors = []
    for i in range(1, 26):
        dept = random.choice(DEPARTMENTS)
        doctors.append({
            "doctor_id": f"D{i:03d}", "department": dept,
            "specialty": SPECIALTIES[dept]
        })

    patient_ids = [p["patient_id"] for p in patients]
    doctor_ids = [d["doctor_id"] for d in doctors]
    doctor_dept = {d["doctor_id"]: d["department"] for d in doctors}

    appointments = []
    for i in range(1, 2001):
        doctor_id = random.choice(doctor_ids)
        appointments.append({
            "appointment_id": f"A{i:05d}",
            "patient_id": random.choice(patient_ids),
            "doctor_id": doctor_id,
            "appointment_date": random_date().isoformat(),
            "department": doctor_dept[doctor_id],
            "status": random.choices(
                ["Completed", "Cancelled", "No-show"], [75, 15, 10]
            )[0],
        })

    admissions = []
    for i in range(1, 401):
        admit = random_date()
        stay = random.randint(1, 14)
        admissions.append({
            "admission_id": f"AD{i:04d}",
            "patient_id": random.choice(patient_ids),
            "department": random.choice(DEPARTMENTS),
            "admission_date": admit.isoformat(),
            "discharge_date": (admit + timedelta(days=stay)).isoformat(),
            "length_of_stay_days": stay,
        })

    # When a bill references an admission, its patient_id matches that admission.
    admissions_by_id = {a["admission_id"]: a for a in admissions}
    billing = []
    for i in range(1, 501):
        admission_id = random.choice(list(admissions_by_id)) if random.random() < 0.7 else ""
        patient_id = (
            admissions_by_id[admission_id]["patient_id"]
            if admission_id else random.choice(patient_ids)
        )
        billing.append({
            "bill_id": f"B{i:04d}", "patient_id": patient_id,
            "admission_id": admission_id, "bill_date": random_date().isoformat(),
            "amount": round(random.uniform(500, 75000), 2),
            "payment_status": random.choices(
                ["Paid", "Pending", "Partially Paid"], [70, 20, 10]
            )[0],
        })

    write_csv("patients.csv",
              ["patient_id", "age_band", "city", "registration_date"], patients)
    write_csv("doctors.csv", ["doctor_id", "department", "specialty"], doctors)
    write_csv("appointments.csv",
              ["appointment_id", "patient_id", "doctor_id", "appointment_date", "department", "status"],
              appointments)
    write_csv("admissions.csv",
              ["admission_id", "patient_id", "department", "admission_date", "discharge_date", "length_of_stay_days"],
              admissions)
    write_csv("billing.csv",
              ["bill_id", "patient_id", "admission_id", "bill_date", "amount", "payment_status"],
              billing)
    print(f"Sample files written to: {OUT}")


if __name__ == "__main__":
    main()
