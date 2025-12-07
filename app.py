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



def main():
    tasks=[]

    while True:
        options()
        choice=input("What is your choice:")
        if choice=="1":
            addtask(tasks)

        elif choice=="2":
            showtasks(tasks)

        
            




