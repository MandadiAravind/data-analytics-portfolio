"""Generate fictional healthcare CSV data for the portfolio project.

All records are synthetic. No real patient data is used.
Run from the project directory:
    python src/generate_sample_data.py
"""

import csv
import random
from datetime import date, timedelta
from pathlib import Path

# A fixed seed makes the sample files reproducible between runs.
random.seed(42)

PROJECT_DIR = Path(__file__).resolve().parents[1]
OUTPUT_DIR = PROJECT_DIR / "data" / "sample"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

CITIES = ["Hyderabad", "Visakhapatnam", "Vijayawada", "Bengaluru", "Chennai"]
DEPARTMENTS = ["Cardiology", "Orthopedics", "Neurology", "General Medicine", "Pediatrics"]
SPECIALTIES = {
    "Cardiology": "Cardiologist",
    "Orthopedics": "Orthopedic Specialist",
    "Neurology": "Neurologist",
    "General Medicine": "General Physician",
    "Pediatrics": "Pediatrician",
}
AGE_BANDS = ["0-17", "18-34", "35-49", "50-64", "65+"]
APPOINTMENT_STATUSES = ["Completed", "Cancelled", "No-show"]
PAYMENT_STATUSES = ["Paid", "Pending", "Partially Paid"]


def write_csv(file_name, fieldnames, rows):
    """Write a list of dictionaries to a CSV file."""
    output_path = OUTPUT_DIR / file_name
    with output_path.open("w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    print(f"Created {output_path.name}: {len(rows)} rows")


def random_date(start_date, end_date):
    """Return a random date between two dates, inclusive."""
    day_count = (end_date - start_date).days
    return start_date + timedelta(days=random.randint(0, day_count))


def main():
    """Create patients, doctors and related operational records."""
    start_date = date(2025, 1, 1)
    end_date = date(2025, 12, 31)

    patients = []
    for patient_number in range(1, 501):
        patients.append({
            "patient_id": f"P{patient_number:04d}",
            "age_band": random.choice(AGE_BANDS),
            "city": random.choice(CITIES),
            "registration_date": random_date(start_date, end_date).isoformat(),
        })

    doctors = []
    for doctor_number in range(1, 26):
        department = random.choice(DEPARTMENTS)
        doctors.append({
            "doctor_id": f"D{doctor_number:03d}",
            "department": department,
            "specialty": SPECIALTIES[department],
        })

    patient_ids = [row["patient_id"] for row in patients]
    doctor_ids = [row["doctor_id"] for row in doctors]
    doctor_department = {row["doctor_id"]: row["department"] for row in doctors}

    appointments = []
    for appointment_number in range(1, 2001):
        doctor_id = random.choice(doctor_ids)
        appointments.append({
            "appointment_id": f"A{appointment_number:05d}",
            "patient_id": random.choice(patient_ids),
            "doctor_id": doctor_id,
            "appointment_date": random_date(start_date, end_date).isoformat(),
            "department": doctor_department[doctor_id],
            "status": random.choices(
                APPOINTMENT_STATUSES, weights=[75, 15, 10], k=1
            )[0],
        })

    admissions = []
    for admission_number in range(1, 401):
        admission_date = random_date(start_date, end_date)
        stay_days = random.randint(1, 14)
        discharge_date = admission_date + timedelta(days=stay_days)
        admissions.append({
            "admission_id": f"AD{admission_number:04d}",
            "patient_id": random.choice(patient_ids),
            "department": random.choice(DEPARTMENTS),
            "admission_date": admission_date.isoformat(),
            "discharge_date": discharge_date.isoformat(),
            "length_of_stay_days": stay_days,
        })

    admission_ids = [row["admission_id"] for row in admissions]
    billing = []
    for bill_number in range(1, 501):
        amount = round(random.uniform(500, 75000), 2)
        billing.append({
            "bill_id": f"B{bill_number:04d}",
            "patient_id": random.choice(patient_ids),
            "admission_id": random.choice(admission_ids) if random.random() < 0.7 else "",
            "bill_date": random_date(start_date, end_date).isoformat(),
            "amount": amount,
            "payment_status": random.choices(
                PAYMENT_STATUSES, weights=[70, 20, 10], k=1
            )[0],
        })

    write_csv(
        "patients.csv",
        ["patient_id", "age_band", "city", "registration_date"],
        patients,
    )
    write_csv(
        "doctors.csv",
        ["doctor_id", "department", "specialty"],
        doctors,
    )
    write_csv(
        "appointments.csv",
        ["appointment_id", "patient_id", "doctor_id", "appointment_date", "department", "status"],
        appointments,
    )
    write_csv(
        "admissions.csv",
        ["admission_id", "patient_id", "department", "admission_date", "discharge_date", "length_of_stay_days"],
        admissions,
    )
    write_csv(
        "billing.csv",
        ["bill_id", "patient_id", "admission_id", "bill_date", "amount", "payment_status"],
        billing,
    )

    print("Synthetic healthcare sample data generation complete.")


if __name__ == "__main__":
    main()
