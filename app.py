def options():
    print("\n---This is a to do app for py python practice--")
    print("1. Add Task")
    print("2. Show task")
    print("3. Delete Task")
    print("4. Exit")

def addtask(tasksparams):
    item=input("Enter what you want to add:")
    tasksparams.append(item)

    print(f"added the item {item} in tasks ")
    

def showtasks(taskparams):
    if not taskparams:
        print("Tasks are empty")

    print("\Your tasks:")
    for i,task in enumerate(taskparams,start=1):
        print(f"{i}. {task}")


def Delete_task(taskparams):
    showtasks(taskparams)
    if not taskparams:
        return
    task_num = int(input("Enter task number to remove: "))
    if 1 <= task_num <= len(taskparams):
        removed = taskparams.pop(task_num - 1)
        print(f"Task '{removed}' removed!")
    else:
        print("Invalid task number!")



def main():
    tasks=[]

    while True:
        options()
        choice=input("What is your choice:")
        if choice=="1":
            addtask(tasks)

        elif choice=="2":
            showtasks(tasks)

        elif choice=="3":
            Delete_task(tasks)

        elif choice=="4":
            print("GoodBye!")
            break
        else:
            print("Invalid choice! Try Again.")

if __name__=="__main__":
    main()

        

        
            




