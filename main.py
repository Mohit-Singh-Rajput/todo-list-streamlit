def add_task():
    task = input("Enter task description: ").strip()

    if not task:
        print("❌ Task cannot be empty.")
        return

    with open("tasks.txt", "a") as file:
        file.write(f"{task} | Pending\n")

    print("✅ Task added successfully!")

def view_tasks():
    try:
        with open("tasks.txt", "r") as file:
            tasks = file.readlines()

        if not tasks:
            print("📭 No tasks found.")
            return

        print("\n--- TASK LIST ---")
        for i, task in enumerate(tasks, start=1):
            task_name, status = task.strip().split(" | ")
            print(f"{i}. {task_name} [{status}]")

    except FileNotFoundError:
        print("📭 No tasks file found.")

def mark_task_completed():
    try:
        with open("tasks.txt", "r") as file:
            tasks = file.readlines()

        if not tasks:
            print("📭 No tasks to update.")
            return

        view_tasks()
        task_no = input("Enter task number to mark completed: ").strip()

        if not task_no.isdigit():
            print("❌ Invalid input.")
            return

        task_no = int(task_no)

        if task_no < 1 or task_no > len(tasks):
            print("❌ Task number out of range.")
            return

        updated_tasks = []

        for i, task in enumerate(tasks, start=1):
            task_name, status = task.strip().split(" | ")

            if i == task_no:
                updated_tasks.append(f"{task_name} | Completed\n")
            else:
                updated_tasks.append(task)

        with open("tasks.txt", "w") as file:
            file.writelines(updated_tasks)

        print("✅ Task marked as completed!")

    except FileNotFoundError:
        print("📭 No tasks file found.")

def delete_task():
    try:
        with open("tasks.txt", "r") as file:
            tasks = file.readlines()

        if not tasks:
            print("📭 No tasks to delete.")
            return

        view_tasks()
        task_no = input("Enter task number to delete: ").strip()

        if not task_no.isdigit():
            print("❌ Invalid input.")
            return

        task_no = int(task_no)

        if task_no < 1 or task_no > len(tasks):
            print("❌ Task number out of range.")
            return

        updated_tasks = []

        for i, task in enumerate(tasks, start=1):
            if i != task_no:
                updated_tasks.append(task)

        with open("tasks.txt", "w") as file:
            file.writelines(updated_tasks)

        print("✅ Task deleted successfully!")

    except FileNotFoundError:
        print("📭 No tasks file found.")

def delete_task():
    try:
        with open("tasks.txt", "r") as file:
            tasks = file.readlines()

        if not tasks:
            print("📭 No tasks to delete.")
            return

        view_tasks()
        task_no = input("Enter task number to delete: ").strip()

        if not task_no.isdigit():
            print("❌ Invalid input.")
            return

        task_no = int(task_no)

        if task_no < 1 or task_no > len(tasks):
            print("❌ Task number out of range.")
            return

        updated_tasks = []

        for i, task in enumerate(tasks, start=1):
            if i != task_no:
                updated_tasks.append(task)

        with open("tasks.txt", "w") as file:
            file.writelines(updated_tasks)

        print("✅ Task deleted successfully!")

    except FileNotFoundError:
        print("📭 No tasks file found.")


def menu():
    print("\n---TO DO LIST---\n")
    print("1. Add Task\n")
    print("2. View Tasks\n")
    print("3. Mark Task as Completed\n")
    print("4. Delete Task\n")
    print("5. Exit\n")

while True:
    menu()
    choice = input("Enter your Choice : ")

    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        mark_task_completed()
    elif choice == "4":
        delete_task()
    elif choice == "5":
        print("Exiting application...")
        break
    else:
        print("Invalid choice!")
