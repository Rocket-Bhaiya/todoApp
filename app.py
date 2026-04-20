import json
import os

if not os.path.exists("data.json"):
    with open("data.json", "w") as f:
        json.dump({"tasks": []}, f)


with open("data.json", "r") as f:
    data = json.load(f)

def add_task(task):
    data["tasks"].append(task)
    with open("data.json", "w") as f:
        json.dump(data, f)
def view_tasks():
    for task in data["tasks"]:
        print(task)

def update_task(old_task, new_task):
    if old_task in data["tasks"]:
        index = data["tasks"].index(old_task)
        data["tasks"][index] = new_task
        with open("data.json", "w") as f:
            json.dump(data, f)
    else:
        print("Task not found!")
def delete_task(task):
    if task in data["tasks"]:
        data["tasks"].remove(task)
        with open("data.json", "w") as f:
            json.dump(data, f)
    else:
        print("Task not found!")
def main():
    while True:
        print("1. Add a new task")
        print("2. View all tasks")
        print("3. Update a task")
        print("4. Delete a task")
        print("5. Exit")
        choice = input("Enter your choice: ")
        if choice == "1":
            task = input("Enter the task: ")
            add_task(task)
            print("Task added successfully!")
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            old_task = input("Enter the task to update: ")
            new_task = input("Enter the new task: ")
            update_task(old_task, new_task)
        elif choice == "4":
            task = input("Enter the task to delete: ")
            delete_task(task)
            print("Task deleted successfully!")
        elif choice == "5":
            break
        else:
            print("Invalid choice!")
if __name__ == "__main__":
    main()