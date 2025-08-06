import csv
import os


class Task:
    def __init__(self, name, description, priority):
        self.name = name
        self.description = description
        self.priority = priority

    def __str__(self):
        return f"Name: {self.name}, Description: {self.description}, Priority: {self.priority}"


class ToDoList:
    def __init__(self, filename="tasks.csv"):
        self.tasks = []
        self.filename = filename
        self.load_tasks()
        
        
    def load_tasks(self):
        if os.path.exists(self.filename):
            with open(self.filename, mode='r', newline='', encoding='utf-8') as file:
                reader = csv.reader(file)
                for row in reader:
                    if len(row) == 3:
                        name, description, priority = row
                        self.tasks.append(Task(name, description, priority))


    def save_tasks(self):
        with open(self.filename, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            for task in self.tasks:
                writer.writerow([task.name, task.description, task.priority])   
                
         
    def add_task(self, task):
        self.tasks.append(task)
        self.save_tasks()


    def delete_task(self, task_name):
        initial_len = len(self.tasks)
        self.tasks = [task for task in self.tasks if task.name != task_name]
        if len(self.tasks) < initial_len:
            self.save_tasks()
            print("Task deleted.")
        else:
            print("Task not found!!!")


    def view_tasks(self):
        if not self.tasks:
            print("No tasks to show.")
        else:
            for idx, task in enumerate(self.tasks, 1):
                print(f"{idx}. {task}")


if __name__ == "__main__":
    import main
    main.menu()