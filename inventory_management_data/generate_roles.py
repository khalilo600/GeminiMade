
import csv

def generate_roles():
    roles = [
        {"RoleID": 1, "RoleName": "Administrator"},
        {"RoleID": 2, "RoleName": "Warehouse Manager"},
        {"RoleID": 3, "RoleName": "Inventory Clerk"},
        {"RoleID": 4, "RoleName": "Sales"},
        {"RoleID": 5, "RoleName": "Viewer"}
    ]
    return roles

def write_to_csv(roles):
    with open('roles.csv', mode='w', newline='') as csv_file:
        fieldnames = ["RoleID", "RoleName"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for role in roles:
            writer.writerow(role)

if __name__ == "__main__":
    roles_data = generate_roles()
    write_to_csv(roles_data)
    print("Generated roles.csv with 5 records.")
