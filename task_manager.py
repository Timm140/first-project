tasks = []

while True:
    print("\n--- Task Manager ---")
    print("1. Add Task")
    print("2. Show Tasks")
    print("3. Exit")

    choice = input("Choose: ")

    if choice == "1":
        task = input("Enter task: ")
        tasks.append(task)
        print("Task added!")

    elif choice == "2":
        print("\nYour Tasks:")
        for i, t in enumerate(tasks):
            print(f"{i+1}. {t}")

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid choice!") 
