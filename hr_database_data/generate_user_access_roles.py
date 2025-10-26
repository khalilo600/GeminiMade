
import csv
import random

def generate_user_access_roles(num_user_access_roles=20):
    user_access_roles = []
    for i in range(1, num_user_access_roles + 1):
        user_access_roles.append({
            "UserAccessRoleID": i,
            "AccountID": random.randint(1, 15),  # Assuming 15 user accounts
            "RoleID": random.randint(1, 5)   # Assuming 5 access roles
        })
    return user_access_roles

def write_to_csv(user_access_roles):
    with open('user_access_roles.csv', mode='w', newline='') as csv_file:
        fieldnames = ["UserAccessRoleID", "AccountID", "RoleID"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for user_access_role in user_access_roles:
            writer.writerow(user_access_role)

if __name__ == "__main__":
    user_access_roles_data = generate_user_access_roles()
    write_to_csv(user_access_roles_data)
    print("Generated user_access_roles.csv with 20 records.")
