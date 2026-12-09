def TO_DO_LIST_MANAGER():
    tasks = []
    done = []

    print("1. Add task")
    print("2. Delete task")
    print("3. Complete task")
    print("4. Exit")

    choice = input("Enter serial number: ")

    if choice == "1":
        task = input("Enter task: ")
        tasks.append(task)
        done.append(False)
        print("Added:", tasks[0])

    elif choice == "2":
        if len(tasks) == 0:
            print("No tasks to delete.")
        else:
            print("1.", tasks[0])
            num = int(input("Enter serial number to delete: "))
            if num == 1:
                tasks.pop(0)
                done.pop(0)
                print("Deleted.")
            else:
                print("Invalid serial number.")

    elif choice == "3":
        if len(tasks) == 0:
            print("No tasks to complete.")
        else:
            if done[0]:
                print("1.", tasks[0], "[Done]")
            else:
                print("1.", tasks[0], "[Pending]")
                num = int(input("Enter serial number to complete: "))
                if num == 1:
                    done[0] = True
                    print("Completed:", tasks[0])
                else:
                    print("Invalid serial number.")

    elif choice == "4":
        print("Bye!")

    else:
        print("Wrong choice. Enter 1, 2, 3, or 4.")



TO_DO_LIST_MANAGER()