import json
import os

FILE = "tasks.json"

def load_tasks():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return []

def save_tasks(tasks):
    with open(FILE, "w") as f:
        json.dump(tasks, f)

def show_tasks(tasks):
    if not tasks:
        print("\n No tasks found!")
        return
    print("\n📋 Your Tasks:")
    for i, task in enumerate(tasks, 1):
        status = "✅" if task["done"] else "❌"
        print(f"  {i}. {status} {task['title']}")

def main():
    tasks = load_tasks()
    while True:
        print("\n==== TO-DO LIST ====")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Complete Task")
        print("4. Delete Task")
        print("5. Exit")
        choice = input("\nChoose: ")

        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            title = input("Enter task: ")
            tasks.append({"title": title, "done": False})
            save_tasks(tasks)
            print("✅ Task added!")
        elif choice == "3":
            show_tasks(tasks)
            num = int(input("Enter task number to complete: ")) - 1
            tasks[num]["done"] = True
            save_tasks(tasks)
            print("✅ Task marked complete!")
        elif choice == "4":
            show_tasks(tasks)
            num = int(input("Enter task number to delete: ")) - 1
            tasks.pop(num)
            save_tasks(tasks)
            print("🗑️ Task deleted!")
        elif choice == "5":
            print("Bye! 👋")
            break
        else:
            print("Invalid choice!")

main()