class Task:
    def __init__(self, task_id, duration, priority):
        self.task_id = task_id
        self.duration = duration
        self.priority = priority


def generate_tasks(count):
    tasks = []
    for i in range(count):
        duration = 3 + (i % 4)
        priority = (i % 3) + 1
        tasks.append(Task(i, duration, priority))
    return tasks
