# To-Do List Application

tasks = []

def show_tasks():
    if len(tasks) == 0:
        print("\nNo tasks available.")
    else:
        print("\nYour Tasks:")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")

while True:
    print("\n--- TO-DO LIST MENU ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Remove Task")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        task = input("Enter task: ")
        tasks.append(task)
        print("Task added successfully!")

    elif choice == "2":
        show_tasks()

    elif choice == "3":
        show_tasks()

        try:
            task_num = int(input("Enter task number to update: "))
            new_task = input("Enter new task: ")

            tasks[task_num - 1] = new_task

            print("Task updated successfully!")

        except:
            print("Invalid task number!")

    elif choice == "4":
        show_tasks()

        try:
            task_num = int(input("Enter task number to remove: "))

            removed = tasks.pop(task_num - 1)

            print(f"Removed task: {removed}")

        except:
            print("Invalid task number!")

    elif choice == "5":
        print("Exiting To-Do List...")
        break

    else:
        print("Invalid choice!")