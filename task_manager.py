class TaskManager:
    def init(self):
        self.tasks = []
        self.load_tasks()

    def load_tasks(self):
        try:
            with open("tasks.txt", "r") as file:
                self.tasks = file.read().splitlines()
        except FileNotFoundError:
            self.tasks = []

    def save_tasks(self):
        with open("tasks.txt", "w") as file:
            for task in self.tasks:
                file.write(task + "\n")

    def add_task(self):
        task = input("Enter task: ")
        self.tasks.append(task)
        self.save_tasks()
        print("Task added and saved!")

    def show_tasks(self):
        print("\nYour Tasks:")
        if not self.tasks:
            print("No tasks yet.")
        else:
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
