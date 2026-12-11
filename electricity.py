
import csv
from datetime import datetime

# Electricity Board Billing Summary Report

def calculate_bill(units):
    if units <= 100:
        amount = units * 1.50
    elif units <= 200:
        amount = (100 * 1.50) + (units - 100) * 2.50
    elif units <= 300:
        amount = (100 * 1.50) + (100 * 2.50) + (units - 200) * 3.50
    else:
        amount = (100 * 1.50) + (100 * 2.50) + (100 * 3.50) + (units - 300) * 5.00

    return amount


def generate_report():
    print("\n ELECTRICITY BOARD BILLING SYSTEM")
    print("----------------------------------")

    customer_id = input("Enter Customer ID: ")
    name = input("Enter Customer Name: ")
    address = input("Enter Address: ")

    previous_reading = int(input("Enter Previous Meter Reading: "))
    current_reading = int(input("Enter Current Meter Reading: "))

    if current_reading < previous_reading:
        print("Invalid meter reading!")
        return

    units = current_reading - previous_reading
    bill_amount = calculate_bill(units)

    date = datetime.now().strftime("%d-%m-%Y")

    print("\n------ BILLING SUMMARY ------")
    print("Customer ID:", customer_id)
    print("Customer Name:", name)
    print("Address:", address)
    print("Previous Reading:", previous_reading)
    print("Current Reading:", current_reading)
    print("Units Consumed:", units)
    print("Bill Amount: Rs.", round(bill_amount, 2))
    print("Billing Date:", date)

    # Export report to CSV
    with open("electricity_billing_report.csv", "a", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([
            customer_id,
            name,
            address,
            previous_reading,
            current_reading,
            units,
            round(bill_amount, 2),
            date
        ])

    print("\nReport exported successfully!")
    print("File: electricity_billing_report.csv")


generate_report()
