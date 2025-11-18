print("Welcome to the To-Do List Application!")
def task():
    print("This is a to-do task.")

    tasks=[]
    done_tasks=[]

    total_tasks=int(input("enter the number of tasks or just go with 1 to start:"))
    for i in range(1,total_tasks+1):
        task_name=input(f"enter task {i} : ")
        tasks.append(task_name)

    print("today's tasks are :\n",tasks)
    while True:
        choice=int(input("enter 1-add task\n2-update task\n3-remove task\n4-view\n5-done\n6-view done tasks\n7-exit\n "))
        if choice==1:
            new_task=input("enter new task to add:")
            tasks.append(new_task)
            print(f"task {new_task} added successfully.")

        elif choice==2:
            update_task=input("enter the task to update:")
            if update_task in tasks:
                new_task_name=input("enter new task:")
                index=tasks.index(update_task)
                tasks[index]=new_task_name
                print(f"task {update_task} is updated to {new_task_name} successfully.")
            else:
                print(f"")

        elif choice==3:
            remove_task=input("enter the task to remove:")
            if remove_task in tasks:
                tasks.remove(remove_task)
                print(f"task {remove_task} is removed successfully.")
            else:
                print(f"tasK {remove_task} is not found for removal, try to enter the name correctly.")
            
        elif choice==4:
            print("today's tasks are:\n",tasks)
            
        elif choice==5:
            done_task=input("enter the task you have completed:")
            if done_task in tasks:
                tasks.remove(done_task)
                done_tasks.append(done_task)
                print(f"congratulations on completing the task {done_task}!")
            else:
                print(f"task '{done_task}' is not found in the list.")

        elif choice==6:
            print("well done:\n",done_tasks)

        elif choice==7:
            print("exiting the application. Have a productive day!")
            break

        else:
            print("invalid choice. please try again with number between 1-7.")

task()


