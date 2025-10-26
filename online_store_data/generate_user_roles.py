
import csv
import random

def generate_user_roles(num_user_roles=60):
    user_roles = []
    for i in range(1, num_user_roles + 1):
        user_roles.append({
            "UserRoleID": i,
            "UserID": random.randint(1, 50),  # Assuming 50 users
            "RoleID": random.randint(1, 4)   # Assuming 4 roles
        })
    return user_roles

def write_to_csv(user_roles):
    with open('user_roles.csv', mode='w', newline='') as csv_file:
        fieldnames = ["UserRoleID", "UserID", "RoleID"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for user_role in user_roles:
            writer.writerow(user_role)

if __name__ == "__main__":
    user_roles_data = generate_user_roles()
    write_to_csv(user_roles_data)
    print("Generated user_roles.csv with 60 records.")
