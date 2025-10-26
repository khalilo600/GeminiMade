
import csv

def generate_access_roles():
    roles = [
        {"RoleID": 1, "RoleName": "HR Administrator"},
        {"RoleID": 2, "RoleName": "HR Manager"},
        {"RoleID": 3, "RoleName": "HR Specialist"},
        {"RoleID": 4, "RoleName": "Recruiter"},
        {"RoleID": 5, "RoleName": "Employee Self-Service"}
    ]
    return roles

def write_to_csv(roles):
    with open('access_roles.csv', mode='w', newline='') as csv_file:
        fieldnames = ["RoleID", "RoleName"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for role in roles:
            writer.writerow(role)

if __name__ == "__main__":
    roles_data = generate_access_roles()
    write_to_csv(roles_data)
    print("Generated access_roles.csv with 5 records.")
