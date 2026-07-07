# basic
# Basic level self made project only use ai for loops in list only

def Prints_Data():
    print("======================================================================")
    print("📝 TO-DO LIST APPLICATION")
    print("======================================================================")
    print("1. Add Task")
    print("2. View All Tasks")
    print("3. View Pending Tasks")
    print("4. Mark Task Complete")
    print("5. Delete Task")
    print("6. Exit")
    print("======================================================================")

Prints_Data()


tasks = []
while True:
    
    def add():
            task = str(input("Enter the Task : "))        
            priority = str(input("Enter the Priority : "))
            print("Your Task Will Added Sucessfully ✅")

            tasks.append(
            {
                "Task": task,
                "Priority": priority,
                "complete": False
            }
        )
             
    def view():
        print(tasks)              
    def pending():
               
        for task in tasks:
            print(f"Task: {task['Task']}")
            print(f"Priority: {task['Priority']}")
            print(f"Completed: {task['complete']}")
            print("-" * 30)
            
        
    def Complete_task():
        num = int(input("Enter task number: "))

        tasks[num - 1]["complete"] = True

        print("Task Completed ✅")
    def delete():
        for task in tasks:
            tasks.clear()
            print("Your task deleted")
  
    def exits():
        exit()

    
    choice = int(input("Enter your choice (1-9): "))
    if choice == 1:
        add()
    elif choice == 2:
        view()
    elif choice == 3:
        pending()
    elif choice == 4:
        Complete_task()
    elif choice == 5 :
        delete()
    elif choice == 6:
        exits()
    
    else:
        print("Try Another time have a nice day")
