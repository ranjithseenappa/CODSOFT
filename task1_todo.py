# task1_todo.py
# Advanced To-Do List with File Persistence

import os

FILE_NAME = "tasks.txt"

def load_tasks():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r") as f:
        return [line.strip() for line in f.readlines()]

def save_tasks(tasks):
    with open(FILE_NAME, "w") as f:
        f.write("\n".join(tasks))

def view_tasks(tasks):
    if not tasks:
        print("✅ No tasks yet! Add your first one.")
    else:
        print("\n📌 Your To-Do List:")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")

def add_task(tasks):
    task = input("Enter new task: ").strip()
    if task:
        tasks.append(task)
        save_tasks(tasks)
        print("✔ Task added successfully!")

def remove_task(tasks):
    view_tasks(tasks)
    try:
        num = int(input("Enter task number to remove: "))
        if 1 <= num <= len(tasks):
            removed = tasks.pop(num - 1)
            save_tasks(tasks)
            print(f"❌ Removed task: {removed}")
        else:
            print("⚠ Invalid number.")
    except ValueError:
        print("⚠ Please enter a number.")

def main():
    tasks = load_tasks()
    while True:
        print("\n--- To-Do Menu ---")
        print("1. View Tasks\n2. Add Task\n3. Remove Task\n4. Exit")
        choice = input("Choose: ")

        if choice == "1":
            view_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            remove_task(tasks)
        elif choice == "4":
            print("👋 Goodbye! All tasks saved.")
            break
        else:
            print("⚠ Invalid choice.")

if __name__ == "__main__":
    main()
