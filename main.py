from tasks import Task, ToDoList

def menu():
    todo_list = ToDoList()

    while True:
        print("\nTo-Do List Menu")
        print("1. Add Task")
        print("2. Delete Task")
        print("3. View Tasks")
        print("4. Exit")
        choice = input("Choose an option (1-4): ")
        print()

        if choice == "1":
            name = input("Enter task name: ")
            if not name.strip():
                print("Task name must not be empty.")
            else:
                description = input("Enter task description: ")
                priority = input("Enter task priority (High/Medium/Low): ")
                task = Task(name, description, priority)
                todo_list.add_task(task)
                print("Task added.")
                
        elif choice == "2":
            name = input("Enter the name of the task to delete: ")
            todo_list.delete_task(name)
        elif choice == "3":
            todo_list.view_tasks()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1-4.")


if __name__ == "__main__":
    menu()