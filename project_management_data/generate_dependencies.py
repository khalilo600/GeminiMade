
import csv
import random

def generate_dependencies(num_dependencies=100):
    dependencies = []
    for i in range(1, num_dependencies + 1):
        task_id = random.randint(1, 200) # Assuming 200 tasks
        depends_on_task_id = random.randint(1, 200)
        # Ensure a task doesn't depend on itself
        while depends_on_task_id == task_id:
            depends_on_task_id = random.randint(1, 200)

        dependencies.append({
            "DependencyID": i,
            "TaskID": task_id,
            "DependsOnTaskID": depends_on_task_id
        })
    return dependencies

def write_to_csv(dependencies):
    with open('dependencies.csv', mode='w', newline='') as csv_file:
        fieldnames = ["DependencyID", "TaskID", "DependsOnTaskID"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        for dependency in dependencies:
            writer.writerow(dependency)

if __name__ == "__main__":
    dependencies_data = generate_dependencies()
    write_to_csv(dependencies_data)
    print("Generated dependencies.csv with 100 records.")
