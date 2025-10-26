
import csv

def generate_categories():
    categories = [
        {"CategoryID": 1, "CategoryName": "Salary"},
        {"CategoryID": 2, "CategoryName": "Groceries"},
        {"CategoryID": 3, "CategoryName": "Rent"},
        {"CategoryID": 4, "CategoryName": "Utilities"},
        {"CategoryID": 5, "CategoryName": "Transportation"},
        {"CategoryID": 6, "CategoryName": "Entertainment"},
        {"CategoryID": 7, "CategoryName": "Dining Out"},
        {"CategoryID": 8, "CategoryName": "Shopping"},
        {"CategoryID": 9, "CategoryName": "Health"},
        {"CategoryID": 10, "CategoryName": "Education"},
        {"CategoryID": 11, "CategoryName": "Savings"},
        {"CategoryID": 12, "CategoryName": "Investments"}
    ]
    return categories

def write_to_csv(categories):
    with open('categories.csv', mode='w', newline='') as csv_file:
        fieldnames = ["CategoryID", "CategoryName"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for category in categories:
            writer.writerow(category)

if __name__ == "__main__":
    categories_data = generate_categories()
    write_to_csv(categories_data)
    print("Generated categories.csv with 12 records.")
