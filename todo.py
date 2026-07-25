print("Welcome to To-Do List App")
tasks = []
while True:
    print("\n1. Add Task  2. Show Tasks  3. Exit")
    choice = input("Enter choice: ")
    
    if choice == "1":
        task = input("Enter task: ")
        tasks.append(task)
        print("Task added!")
    elif choice == "2":
        if len(tasks) == 0:
            print("No tasks yet")
        else:
            print("Your Tasks:")
            for i, task in enumerate(tasks, 1):
                print(i, ".", task)
    elif choice == "3":
        print("Goodbye!")
        break
    else:
        print("Invalid choice")
