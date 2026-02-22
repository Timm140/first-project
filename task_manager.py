class TaskManager:
    def init(self):
        self.tasks = []

    def add_task(self):
        task = input("Enter task: ")
        self.tasks.append(task)
        print("Task added!")

    def show_tasks(self):
        print("\nYour Tasks:")
        for i, t in enumerate(self.tasks):
            print(f"{i+1}. {t}")


manager = TaskManager()

while True:
    print("\n--- Task Manager ---")
    print("1. Add Task")
    print("2. Show Tasks")
    print("3. Exit")

    choice = input("Choose: ")

    if choice == "1":
        manager.add_task()

    elif choice == "2":
        manager.show_tasks()

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")
