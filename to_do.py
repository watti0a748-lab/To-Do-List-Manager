import json
import os
FILE = "tasks.json"


def load_tasks():
    if os.path.exists(FILE):
        with open(FILE, "r") as file:
            return json.load(file)

    return []
def save_tasks(tasks):
    with open(FILE, "w") as file:
        json.dump(tasks, file, indent=4)


def show_tasks(tasks):
    if not tasks:
        print("\nNo tasks available.")
        return

    print("\n==== YOUR TASK ====")
    for i, task in enumerate(tasks, 1):
        status = "Done" if task["completed"] else "pending"
        print(f"{i}. {task['title']} [{status}]")

def  add_task(tasks):
    title = input("Enter task: ").strip()

    if not title:
        print("Task cannot be empty.")
        return

    tasks.append({
        "title": title,
        "completed": False
    }) 

    save_tasks(tasks)
    print("Task added successfully!")

def complete_task(tasks):
    show_tasks(tasks)

    if not tasks:
        return

    try:
        number = int(input("Enter task number:"))

        if 1 <= number <= len(tasks):
            tasks[number - 1]["completed"] = True
            save_tasks(tasks)
            print("Task completed!")    

        else:
            print("Invalid task number.") 

    except ValueError:
        print("Enter a valid number.")

def delete_task(tasks):
    show_tasks(tasks)

    if not tasks:
        return


    try:
        number = int(input("Enter task number:"))

        if 1<= number <= len(tasks):
            removed = tasks.pop(number - 1)
            save_tasks(tasks)
            print(f"Deleted: {removed['title']}")
        else:
            print("Invalid task number.")

    except ValueError:
        print("Enter a valid number.")

def main():
    tasks = load_tasks()

    while True:
        print("\n==== PYTHON TO-DO LIST ====")
        print("1. Add Task")
        print("2. View Tasks") 
        print("3. Complete Task") 
        print("4. Delete Task")   
        print("5. Exit")      

        choice = input("Choose an option:")

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            show_tasks(tasks)
        elif choice == "3":
            complete_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")   

if __name__ == "__main__":
    main()                                                        