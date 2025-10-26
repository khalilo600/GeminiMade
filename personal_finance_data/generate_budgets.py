
import csv
from faker import Faker
import random

fake = Faker()

def generate_budgets(num_budgets=50):
    budgets = []
    for i in range(1, num_budgets + 1):
        budgets.append({
            "BudgetID": i,
            "CategoryID": random.randint(1, 12),  # Assuming 12 categories
            "Month": random.randint(1, 12),
            "Year": fake.year(),
            "BudgetAmount": round(random.uniform(50, 2000), 2)
        })
    return budgets

def write_to_csv(budgets):
    with open('budgets.csv', mode='w', newline='') as csv_file:
        fieldnames = ["BudgetID", "CategoryID", "Month", "Year", "BudgetAmount"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for budget in budgets:
            writer.writerow(budget)

if __name__ == "__main__":
    budgets_data = generate_budgets()
    write_to_csv(budgets_data)
    print("Generated budgets.csv with 50 records.")
