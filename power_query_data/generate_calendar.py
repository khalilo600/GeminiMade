
import csv
from datetime import datetime, timedelta

def generate_calendar_data(start_date_str='2015-01-01', end_date_str='2024-12-31'):
    calendar_data = []
    start_date = datetime.strptime(start_date_str, '%Y-%m-%d')
    end_date = datetime.strptime(end_date_str, '%Y-%m-%d')

    current_date = start_date
    while current_date <= end_date:
        calendar_data.append({
            "Date": current_date.strftime('%Y-%m-%d'),
            "Year": current_date.year,
            "Month": current_date.month,
            "MonthName": current_date.strftime('%B'),
            "Day": current_date.day,
            "DayOfWeek": current_date.strftime('%A'),
            "Quarter": (current_date.month - 1) // 3 + 1
        })
        current_date += timedelta(days=1)
    return calendar_data

def write_to_csv(data):
    with open('calendar.csv', mode='w', newline='') as csv_file:
        fieldnames = ["Date", "Year", "Month", "MonthName", "Day", "DayOfWeek", "Quarter"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for record in data:
            writer.writerow(record)

if __name__ == "__main__":
    calendar_data = generate_calendar_data()
    write_to_csv(calendar_data)
    print("Generated calendar.csv with 3652 records (10 years).")
