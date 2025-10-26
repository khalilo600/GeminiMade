
import csv
import random

def generate_billing(num_billing_records=200):
    billing = []
    for i in range(1, num_billing_records + 1):
        total_amount = round(random.uniform(50, 1000), 2)
        amount_paid_by_insurance = round(random.uniform(0, total_amount), 2)
        amount_paid_by_patient = total_amount - amount_paid_by_insurance
        billing.append({
            "BillingID": i,
            "AppointmentID": i,  # Assuming one billing record per appointment
            "TotalAmount": total_amount,
            "AmountPaidByInsurance": amount_paid_by_insurance,
            "AmountPaidByPatient": amount_paid_by_patient
        })
    return billing

def write_to_csv(billing):
    with open('billing.csv', mode='w', newline='') as csv_file:
        fieldnames = ["BillingID", "AppointmentID", "TotalAmount", "AmountPaidByInsurance", "AmountPaidByPatient"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for record in billing:
            writer.writerow(record)

if __name__ == "__main__":
    billing_data = generate_billing()
    write_to_csv(billing_data)
    print("Generated billing.csv with 200 records.")
