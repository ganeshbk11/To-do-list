import json
from task import Task
                
                
def save_tasks(tasks: list) -> None:
    data = []
    for task in tasks:
        dict_task = task.to_dict()
        data.append(dict_task)
    with open("tasks.json","w") as file:
        json.dump(data, file)
        
def load_tasks() -> list :
    try:
        with open("tasks.json","r") as file:
            data = json.load(file)
            tasks = []
            for item in data:
                task = Task(title=item["title"],is_done=item["is_done"])
                tasks.append(task)       
            return tasks
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        return []