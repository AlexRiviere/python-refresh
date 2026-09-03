class Worker:
    def __init__(self, worker_id):
        self.worker_id = worker_id
        self.tasks_completed = 0
        self.total_time = 0

    def dispatch(self, task):
        self.total_time += task.duration
        print(f"worker {self.worker_id} total time {self.total_time}")
        self.tasks_completed += 1
