from task import Task
from storage import save_tasks, load_tasks


def add_tasks(tasks:list) -> None:
    title = input("Enter task title:")
    new_task = Task(title=title)
    
    tasks.append(new_task)
    
    save_tasks(tasks)
    print("Task added!")
    
def view_tasks(tasks: list) -> None:
    if tasks == []:
        print("No task found!")
    else:
        for index, task in enumerate(tasks, start=1):
            print(f"{index}. {task}")
        
def mark_task_done(tasks: list) -> None:
    view_tasks(tasks)
    
    ans = int(input("enter task number to  mark as done: "))
    tasks[ans - 1].mark_done()
    save_tasks(tasks)
    print("Task marked as done!")
    
def delete_task(tasks: list) -> None:
    view_tasks(tasks)
    ans = int(input("Enter task number to delete:"))
    tasks.pop(ans-1)
    save_tasks(tasks)
    print("Task  deleted")
    
def main():
    tasks=load_tasks()
    while True:
        print("=======Task Manager=======")
        print("1. Add task")
        print("2. View tasks")
        print("3. Mark task as done")
        print("4. Delete task")
        print("5. Exit")
        
        choice = input("choose the option:")
        
        if choice == "1":
            add_tasks(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            mark_task_done(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            print("exited")
            break
        else:
            print("choose option form the above")
            
            
            
            
if __name__ == "__main__":
    main()
        

        
        