tasks = []

# Load saved tasks
try:
    file = open("tasks.txt", "r")
    for line in file:
        tasks.append(line.strip())
    file.close()
except FileNotFoundError:
    pass

# Show the menu until the user exits
while True:
    print("\n1. Add task")
    print("2. View tasks")
    print("3. Complete task")
    print("4. Delete task")
    print("5. Exit")
    choice = input("Choose: ")

    if choice == "1":
        tasks.append(input("Enter task: "))
    elif choice == "2":
        for number in range(len(tasks)):
            print(number + 1, tasks[number])
    elif choice == "3":
        number = int(input("Task number: ")) - 1
        tasks[number] = tasks[number] + " (Completed)"
    elif choice == "4":
        number = int(input("Task number: ")) - 1
        tasks.pop(number)
    elif choice == "5":
        file = open("tasks.txt", "w")
        for task in tasks:
            file.write(task + "\n")
        file.close()
        print("Goodbye!")
        break
    else:
        print("Choose a number from 1 to 5.")